"""One business-state layer; filesystem/index effects remain in verified producer transactions."""
from __future__ import annotations

import json
import os
import re
import subprocess
import uuid
from contextvars import ContextVar
from datetime import datetime, timezone
from pathlib import Path
import yaml

from . import state_store as store
from .common import CATEGORIES, digest, document, inside, json_write, relative, source_url

MATERIALIZING = ContextVar('state_materializing', default=frozenset())


def initialize(root):
    # Preserve original timestamps/IDs, including timestamp-less legacy reading baselines.
    bundle = store.export_events(root)
    result = store.import_events(root, bundle)
    with store.locked(root):
        json_write(Path(root) / 'storage/runtime/state-device.json', store.device(root))
    migrate_legacy_lifecycle(root)
    return result


def migrate_legacy_lifecycle(root):
    """Use recorded IDs or matching committed Markdown; never infer identity from a filename."""
    root = Path(root)
    unresolved, candidates, known_identities = [], [], []
    for path in (root / 'storage/trash').glob('*/deletion.json'):
        manifest = json.loads(path.read_text(encoding='utf-8'))
        if manifest.get('card_id') and manifest.get('sha256'):
            known_identities.append(manifest)
        if manifest.get('state_event') or manifest.get('status') not in ('completed', 'restored'):
            continue
        active = manifest['status'] == 'restored'
        candidates.append((manifest, 'active' if active else 'trashed',
                           manifest.get('restored_at') if active else manifest.get('completed_at', manifest.get('deleted_at'))))
    audit = root / 'storage/deletion-log.jsonl'
    if audit.exists():
        for line in audit.read_text(encoding='utf-8').splitlines():
            row = json.loads(line)
            if row.get('status') == 'permanently_purged':
                candidates.append((row, 'purged', row.get('purged_at')))
    for value, target, date in candidates:
        path = value.get('source_path', '')
        if not re.fullmatch(r'(robotics|llm|papers|tools)/[a-z0-9]+(?:-[a-z0-9]+)*\.md', path):
            unresolved.append({'path': path, 'reason': 'Legacy path is invalid'})
            continue
        card_id, checksum = value.get('card_id'), value.get('sha256')
        if not card_id or not checksum:
            known = [item for item in known_identities if item.get('source_path') == path
                     and item.get('title') and item.get('title') == value.get('title')]
            if len({item['card_id'] for item in known}) == 1:
                card_id, checksum = known[-1]['card_id'], known[-1]['sha256']
        if not card_id or not checksum:
            matches = []
            history = subprocess.run(['git', 'log', '--all', '--format=%H', '-30', '--', path],
                                     cwd=root, capture_output=True, timeout=20)
            for commit in history.stdout.decode('ascii', 'replace').splitlines():
                if not re.fullmatch('[a-f0-9]{40,64}', commit):
                    continue
                blob = subprocess.run(['git', 'show', commit + ':' + path], cwd=root, capture_output=True, timeout=10)
                if blob.returncode:
                    continue
                text = blob.stdout.decode('utf-8')
                front = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)', text, re.S)
                title = re.search(r'^#\s+(.+)$', text, re.M)
                if front and title and title.group(1).strip() == value.get('title'):
                    meta = yaml.safe_load(front.group(1))
                    if isinstance(meta, dict) and store.valid_id(meta.get('card_id')):
                        matches.append((meta['card_id'], digest(blob.stdout)))
            if len({item[0] for item in matches}) != 1:
                unresolved.append({'path': path, 'reason': 'No unique stable card ID in legacy record/committed Markdown'})
                continue
            card_id, checksum = matches[0]
        if not date:
            unresolved.append({'path': path, 'reason': 'Legacy operation time is missing'})
            continue
        request_id = uuid.uuid5(uuid.NAMESPACE_URL, 'legacy-state:' + str(value.get('id')) + ':' + path + ':' + target).hex
        operation = datetime.fromisoformat(date)
        if operation.tzinfo is None:
            unresolved.append({'path': path, 'reason': 'Legacy time has no timezone'})
            continue
        clock = operation.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%fZ')
        # Historical success is not a new restore request. Preserve its time even if now superseded.
        event = store.prepare(root, 'card', card_id, 'lifecycle',
                              {'state': target, 'path': path, 'sha256': checksum, 'delete_id': value['id']},
                              request_id, operation_at=clock)[1]
        store.publish(root, event)
    json_write(root / 'storage/runtime/state-legacy-migration.json', {'unresolved': unresolved})


def record_if_changed(root, object_type, object_id, field, value):
    with store.locked(root):
        current = store.projection(store.load(root), object_type, object_id, field)
    if current['has_history'] and current['value'] == value:
        return current['event_id']
    return store.record(root, object_type, object_id, field, value, uuid.uuid4().hex)


def capture_id(metadata, path, url=''):
    return metadata.get('capture_id') or digest(url + '\0' + str(metadata.get('created', '')) + '\0' + Path(path).name)


def observe_card(root, path):
    path = inside(root, path)
    meta, _ = document(path)
    card_id = meta.get('card_id')
    if meta.get('record_kind') != 'knowledge_card' or not store.valid_id(card_id):
        raise ValueError('A stable knowledge card ID is required')
    value = {'path': relative(root, path), 'sha256': digest(path.read_bytes()),
             'category': path.parent.name, 'subcategory': str(meta.get('subcategory', '')),
             'archives': meta.get('archive_manifests', [])}
    record_if_changed(root, 'card', card_id, 'content_revision', value)
    record_if_changed(root, 'card', card_id, 'index_policy',
                      meta.get('status') == 'processed' and meta.get('graph_include') is True)


def observe_capture(root, path, url=''):
    path = inside(root, path)
    meta, body = document(path)
    identity = capture_id(meta, path, url or source_url(body))
    record_if_changed(root, 'capture', identity, 'workflow', meta.get('status', 'inbox'))
    return identity


def observe_source(root, manifest_path):
    path = inside(root, manifest_path)
    value = json.loads(path.read_text(encoding='utf-8'))
    if value.get('complete') is not True:
        return
    record_if_changed(root, 'source', digest(relative(root, path)), 'selected_revision', {
        'manifest': relative(root, path), 'sha256': digest(path.read_bytes()),
        'commit': value.get('commit'), 'kind': value.get('kind'),
        'local_content_retained': value.get('local_content_retained', True),
        'history_archived': value.get('history_archived')})


def observe_release(root, revision, documents):
    if not isinstance(revision, str) or len(revision) != 64:
        raise ValueError('A processed index revision is required')
    record_if_changed(root, 'library', 'main', 'published_release', {
        'revision': revision, 'cards': len(documents),
        'document_inventory_sha256': store.digest(documents)})


def blocked_cards(root):
    return {key: row for key, row in store.lifecycle(root).items() if row['value']['state'] != 'active'}


def assert_readable(root, card_id):
    if card_id in blocked_cards(root):
        raise ValueError('Card is deleted or permanently purged')


def transaction_event(root, job, manifest, target):
    """Prepare before effects. A manifest/outbox witness commits only after verified success."""
    if job.get('sync_event_id'):
        key = job['sync_event_id']
        with store.locked(root):
            events = store.load(root)
            event = events[key]
            latest = store.projection(events, 'card', manifest['card_id'], 'lifecycle')
        if latest['event_id'] != key:
            raise ValueError('A newer lifecycle operation superseded this task')
        return event
    with store.locked(root):
        current = store.projection(store.load(root), 'card', manifest['card_id'], 'lifecycle')
    if target == 'active' and current['value'] and current['value']['state'] == 'purged':
        raise ValueError('Permanently purged cards require a new capture, not ordinary restore')
    title = str(manifest.get('title') or Path(manifest['source_path']).stem).strip()[:500]
    value = {'state': target, 'path': manifest['source_path'], 'sha256': manifest['sha256'],
             'delete_id': manifest['id'], 'title': title or Path(manifest['source_path']).stem[:500]}
    request_id = uuid.uuid5(uuid.NAMESPACE_URL, job['id'] + ':' + manifest['card_id'] + ':' + target).hex
    operation_at = job.get('created_at')
    if operation_at:
        date = datetime.fromisoformat(operation_at)
        if date.tzinfo is None:
            raise ValueError('Job creation time must include its timezone')
        operation_at = date.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%fZ')
    return store.prepare(root, 'card', manifest['card_id'], 'lifecycle', value, request_id, operation_at=operation_at)[1]


def finalize_event(job, event):
    if job.get('sync_event_id'):
        return event
    return {**event, 'committed_at': max(store.timestamp(), event['operation_at'])}


def commit_transaction(root, job, event):
    key = store.publish(root, event)
    effect = {'delete': 'trashed', 'restore': 'active', 'purge': 'purged'}[job['operation']]
    if not job.get('sync_event_id') or effect == job.get('sync_target'):
        store.acknowledge(root, key)


def validate_effect(root, event):
    key = store.digest(event)
    with store.locked(root):
        events = store.load(root)
        current = store.projection(events | {key: event}, event['object_type'], event['object_id'], event['field'])
    if current['event_id'] != key:
        raise ValueError('A newer operation superseded this transaction; apply its state instead')


def append_audit_once(root, event, audit_path=None):
    path = Path(audit_path) if audit_path is not None else Path(root) / 'storage/deletion-log.jsonl'
    with store.locked(root):
        if path.exists():
            for line in path.read_text(encoding='utf-8').splitlines():
                try:
                    previous = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if (isinstance(previous, dict) and previous.get('id') == event.get('id') and
                        previous.get('status') == event.get('status') and
                        previous.get('source_path') == event.get('source_path')):
                    return
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('a', encoding='utf-8', newline='\n') as stream:
            stream.write(json.dumps(event, ensure_ascii=False, separators=(',', ':')) + '\n')
            stream.flush()
            os.fsync(stream.fileno())


def recover_outbox(root, audit_writer=None):
    """Only completed durable witnesses may publish. Failed/rolled-back manifests never do."""
    recovered = 0
    for path in (Path(root) / 'storage/trash').glob('*/deletion.json'):
        manifest = json.loads(path.read_text(encoding='utf-8'))
        event = manifest.get('state_event')
        if event and manifest.get('status') in ('completed', 'restored'):
            state = event['value']['state']
            if (state == 'trashed' and manifest['status'] == 'completed') or (state == 'active' and manifest['status'] == 'restored'):
                store.publish(root, event)
                if manifest.get('state_acknowledge', True):
                    store.acknowledge(root, store.digest(event))
                recovered += 1
    # Purge witnesses live outside the directory being removed.
    for path in (Path(root) / 'storage/runtime/state-purge-outbox').glob('*.json'):
        witness = json.loads(path.read_text(encoding='utf-8'))
        if all(not inside(root, name).exists() for name in witness['absent_paths'] + witness['source_absent']):
            write_audit = audit_writer or (lambda record: append_audit_once(root, record))
            for record in witness.get('audit_records', []):
                write_audit(record)
            if not witness.get('finalized'):
                for item in witness['items']:
                    if item.get('local_event'):
                        item['event'] = finalize_event({}, item['event'])
                witness['finalized'] = True
                json_write(path, witness)
            for item in witness['items']:
                store.publish(root, item['event'])
                if item['acknowledge']:
                    store.acknowledge(root, store.digest(item['event']))
            path.unlink()
            recovered += 1
    return recovered


def plan_lifecycle(root):
    """Return safe work for the existing queue; never delete files from a state GET/import."""
    plans = []
    local_receipts = store.receipts(root)
    with store.locked(root):
        own_id = store.device(root)['device_id']
    applied = local_receipts.get(own_id, {})
    shared = store.business(root)
    revisions = {row['object_id']: row for row in shared if row['field'] == 'content_revision'}
    current_cards = {}
    for category in CATEGORIES:
        for path in (Path(root) / category).glob('*.md'):
            meta, _ = document(path)
            card_id = meta.get('card_id')
            if meta.get('record_kind') == 'knowledge_card' and store.valid_id(card_id):
                current_cards.setdefault(card_id, []).append((path, meta))
    for row in [row for row in shared if row['field'] == 'lifecycle']:
        card_id = row['object_id']
        if row['event_id'] in applied:
            continue
        value = row['value']
        matches = []
        same_card_trash = []
        for path in (Path(root) / 'storage/trash').glob('*/deletion.json'):
            manifest = json.loads(path.read_text(encoding='utf-8'))
            deletion_id = (manifest.get('state_event') or {}).get('value', {}).get('delete_id', manifest.get('id'))
            if manifest.get('card_id') == card_id and manifest.get('status') == 'completed':
                same_card_trash.append((path, manifest))
                if deletion_id == value['delete_id']:
                    matches.append((path, manifest))
        if not matches and value['state'] != 'active' and same_card_trash:
            # An offline reader may repeat an already-applied delete with a new delete_id.
            matches = [max(same_card_trash,
                           key=lambda item: (str(item[1].get('deleted_at', '')),
                                             str(item[1].get('id', ''))))]
        matches.sort(key=lambda item: (str(item[1].get('deleted_at', '')), str(item[1].get('id', ''))), reverse=True)
        plan = {'card_id': card_id, 'event_id': row['event_id'], 'target': value['state'],
                'path': value['path'], 'sha256': value['sha256']}
        candidates = current_cards.get(card_id, [])
        if len(candidates) == 1:
            card, _ = candidates[0]
            card_path = relative(root, card)
            actual_sha = digest(card.read_bytes())
            revision = revisions.get(card_id)
            newer_content = (value['state'] == 'active' and revision and revision['value']['path'] == card_path
                             and revision['value']['sha256'] == actual_sha
                             and revision['operation_at'] >= row['operation_at'])
            if value['state'] == 'active':
                if card_path != value['path'] or (actual_sha != value['sha256'] and not newer_content):
                    plan.update(status='waiting', reason='Waiting for the requested active card version')
                else:
                    plan.update(status='verify_active')
            else:
                # A deletion request names the stable card identity. Apply it to that
                # identity's current version even when the reader's snapshot is older.
                plan.update(status='action', operation='delete',
                            payload={'path': card_path, 'sha256': actual_sha})
        elif len(candidates) > 1:
            plan.update(status='waiting', reason='Duplicate files share this stable card ID; automatic selection is unsafe')
        elif value['state'] == 'active' and len(matches) == 1:
            plan.update(status='action', operation='restore', payload={'id': matches[0][1]['id']})
        elif value['state'] == 'purged' and matches:
            plan.update(status='action', operation='purge', payload={'id': matches[0][1]['id']})
        elif value['state'] == 'trashed' and len(matches) == 1:
            plan.update(status='verify_trashed')
        elif value['state'] == 'purged':
            plan.update(status='verify_purged')
        else:
            plan.update(status='waiting', reason='Matching local card/trash bytes have not arrived')
        plans.append(plan)
    return plans


def overview(root, consumer=False):
    business = store.business(root)
    if consumer:
        business = [row for row in business if row['object_type'] == 'card' and row['field'] in ('reading', 'lifecycle')]
        return {'schema_version': 2, 'business': business, 'merge': 'latest_operation_at'}
    jobs = []
    for path in (Path(root) / 'storage/delete-jobs').glob('*.json'):
        value = json.loads(path.read_text(encoding='utf-8'))
        jobs.append({key: value.get(key) for key in ('id', 'operation', 'status', 'updated_at', 'sync_event_id', 'error')})
    inventory = []
    for category in (*CATEGORIES, 'inbox'):
        for path in (Path(root) / category).glob('*.md'):
            meta, _ = document(path)
            inventory.append({'path': relative(root, path), 'card_id': meta.get('card_id'),
                              'record_kind': meta.get('record_kind'), 'status': meta.get('status'),
                              'graph_include': meta.get('graph_include'), 'sha256': digest(path.read_bytes()),
                              'archives': meta.get('archive_manifests', [])})
    sources = []
    for name in sorted({name for item in inventory if item['record_kind'] == 'knowledge_card' for name in item['archives']}):
        path = inside(root, name)
        source = json.loads(path.read_text(encoding='utf-8')) if path.is_file() else {}
        content = source.get('mirror') if source.get('kind') == 'github' else source.get('content')
        sources.append({'manifest': name, 'manifest_present': path.is_file(),
                        'manifest_complete': source.get('complete', False),
                        'content_present': bool(content and inside(root, content).exists()),
                        'commit': source.get('commit'), 'history_archived': source.get('history_archived'),
                        'local_content_retained': source.get('local_content_retained', True)})
    with store.locked(root):
        local = store.device(root) if (Path(root) / 'storage/runtime/state-device.json').exists() else {'device_id': None}
    pointer = Path(root) / 'storage/read-releases/active.json'
    legacy = Path(root) / 'storage/runtime/state-legacy-migration.json'
    index = local_index(root)
    pending_content = []
    for row in business:
        if row['field'] == 'content_revision':
            path = inside(root, row['value']['path'])
            if not path.is_file() or digest(path.read_bytes()) != row['value']['sha256']:
                pending_content.append({'card_id': row['object_id'], 'event_id': row['event_id'],
                                        'reason': 'Waiting for the matching content version from Git'})
    return {'schema_version': 2, 'merge': 'latest_operation_at', 'business': business,
            'applied': store.receipts(root), 'pending_lifecycle': plan_lifecycle(root), 'pending_content': pending_content,
            'legacy_migration': json.loads(legacy.read_text(encoding='utf-8')) if legacy.exists() else {'unresolved': []},
            'local': {'device_id': local['device_id'], 'inventory': inventory, 'sources': sources, 'jobs': jobs,
                      'reader': json.loads(pointer.read_text(encoding='utf-8')) if pointer.exists() else None,
                      'index': index, 'production_lock_present': (Path(root) / 'storage/.memory.lock').exists()},
            'coordination': {'mode': 'single_producer', 'distributed_lease_implemented': False}}


def publish_inventory(root):
    from .graph import cards
    documents = cards(root)
    for card in documents:
        observe_card(root, card['path'])
        for name in card['metadata'].get('archive_manifests', []):
            observe_source(root, name)
    for category in ('inbox', *CATEGORIES):
        for path in (Path(root) / category).glob('*.md'):
            meta, _ = document(path)
            if meta.get('record_kind') != 'knowledge_card' and meta.get('type') in ('web', 'x', 'github'):
                observe_capture(root, path)
    expected = {card['path']: card['sha256'] for card in documents}
    active = local_index(root)['active'] or {}
    if active.get('status') == 'processed' and {d['path']: d['sha256'] for d in active.get('documents', [])} == expected:
        observe_release(root, active['revision'], expected)
    return overview(root)


def local_index(root):
    base = Path(root) / 'storage/lightrag/codex_index'
    result = {'live_service_checked': False, 'active': None, 'job': None, 'active_pointer': None}
    for name in ('active', 'job'):
        path = base / (name + '.json')
        if path.exists():
            result['active_pointer' if name == 'active' else 'job'] = json.loads(path.read_text(encoding='utf-8'))
    generation = (result['active_pointer'] or {}).get('generation')
    if generation:
        if not isinstance(generation, str) or not re.fullmatch('[a-f0-9]{64}-[a-f0-9]{8}', generation):
            raise ValueError('Invalid local index generation')
        manifest = base / generation / 'manifest.json'
        if manifest.exists():
            result['active'] = json.loads(manifest.read_text(encoding='utf-8'))
    return result
