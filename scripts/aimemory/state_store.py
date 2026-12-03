"""Shared immutable business events; last operation wins independently for each field."""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
import uuid
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .common import json_write

FIELDS = {
    'reading': ('card', bool), 'lifecycle': ('card', dict),
    'workflow': ('capture', str), 'routing': ('capture', dict),
    'content_revision': ('card', dict), 'index_policy': ('card', bool),
    'selected_revision': ('source', dict), 'published_release': ('library', dict),
}
BASELINE = '0001-01-01T00:00:00.000000Z'


class StateConflict(ValueError):
    pass


def encoded(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8')


def digest(value):
    return hashlib.sha256(encoded(value)).hexdigest()


def valid_id(value):
    return isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9:_.-]{0,199}', value)


def timestamp():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%fZ')


def valid_time(value):
    if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{6}Z', value):
        return False
    try:
        datetime.strptime(value, '%Y-%m-%dT%H:%M:%S.%fZ')
        return True
    except ValueError:
        return False


@contextmanager
def locked(root, *, name='state'):
    target = Path(root) / 'storage/runtime' / (name + '.lock')
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('a+b') as stream:
        deadline = time.monotonic() + 10
        while True:
            try:
                stream.seek(0)
                if os.name == 'nt':
                    import msvcrt
                    msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if time.monotonic() >= deadline:
                    raise TimeoutError('State store is busy; retry')
                time.sleep(.02)
        try:
            stream.seek(0, 2)
            if stream.tell() == 0:
                stream.write(b'0')
                stream.flush()
            yield
        finally:
            stream.seek(0)
            if os.name == 'nt':
                msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(stream, fcntl.LOCK_UN)


def validate_value(object_type, object_id, field, value):
    if field not in FIELDS or object_type != FIELDS[field][0] or not valid_id(object_id) or type(value) is not FIELDS[field][1]:
        raise ValueError('Invalid state dimension or value')
    if field == 'workflow' and value not in ('inbox', 'analyzing', 'processed', 'archived'):
        raise ValueError('Invalid capture workflow')
    shapes = {
        'routing': {'kind', 'repositories', 'source_sha256'},
        'content_revision': {'path', 'sha256', 'category', 'subcategory', 'archives'},
        'selected_revision': {'manifest', 'sha256', 'commit', 'kind', 'local_content_retained', 'history_archived'},
        'published_release': {'revision', 'cards', 'document_inventory_sha256'},
    }
    if field in shapes:
        if set(value) != shapes[field]:
            raise ValueError('Invalid state metadata fields')
        hashes = {'routing': ['source_sha256'], 'content_revision': ['sha256'],
                  'selected_revision': ['sha256'], 'published_release': ['revision', 'document_inventory_sha256']}[field]
        if any(not isinstance(value[key], str) or not re.fullmatch('[a-f0-9]{64}', value[key]) for key in hashes):
            raise ValueError('Invalid state metadata checksum')
    if field == 'content_revision':
        if (not isinstance(value['path'], str) or not re.fullmatch(r'(robotics|llm|papers|tools)/[a-z0-9]+(?:-[a-z0-9]+)*\.md', value['path'])
                or value['category'] != value['path'].split('/')[0] or not isinstance(value['subcategory'], str)
                or not isinstance(value['archives'], list) or any(not isinstance(p, str) or not p.startswith('storage/') or '..' in p.split('/') for p in value['archives'])):
            raise ValueError('Invalid content revision')
    if field == 'routing':
        if (value['kind'] not in ('project', 'post', 'mixed', 'web', 'unresolved') or not isinstance(value['repositories'], list)
                or any(not isinstance(url, str) or not url.startswith('https://github.com/') for url in value['repositories'])):
            raise ValueError('Invalid routing decision')
    if field == 'selected_revision':
        if (not isinstance(value['manifest'], str) or not value['manifest'].startswith('storage/') or '..' in value['manifest'].split('/')
                or type(value['local_content_retained']) is not bool or value['history_archived'] not in (None, True, False)
                or (value['commit'] is not None and (not isinstance(value['commit'], str) or not re.fullmatch('[a-f0-9]{40,64}', value['commit'])))):
            raise ValueError('Invalid source revision')
    if field == 'published_release' and (type(value['cards']) is not int or not 0 <= value['cards'] <= 1000):
        raise ValueError('Invalid published corpus size')
    if field == 'lifecycle':
        if (set(value) not in ({'state', 'path', 'sha256', 'delete_id'},
                              {'state', 'path', 'sha256', 'delete_id', 'title'}) or
                value['state'] not in ('active', 'trashed', 'purged') or
                not isinstance(value['path'], str) or
                not re.fullmatch(r'(robotics|llm|papers|tools)/[a-z0-9]+(?:-[a-z0-9]+)*\.md', value['path']) or
                not isinstance(value['sha256'], str) or not re.fullmatch('[a-f0-9]{64}', value['sha256']) or
                not isinstance(value['delete_id'], str) or not re.fullmatch('[a-f0-9]{32}', value['delete_id']) or
                ('title' in value and (not isinstance(value['title'], str) or not value['title'].strip() or len(value['title']) > 500))):
            raise ValueError('Invalid lifecycle transaction')
    if len(encoded(value)) > 32768:
        raise ValueError('State metadata is too large')


def validate(event, event_id):
    if not isinstance(event, dict) or type(event.get('schema_version')) is not int or digest(event) != event_id:
        raise ValueError('State event integrity check failed')
    if event.get('schema_version') == 1:
        if (set(event) != {'schema_version', 'request_id', 'card_id', 'is_read', 'parents'} or
                not valid_id(event['card_id']) or type(event['is_read']) is not bool or
                not isinstance(event['parents'], list) or len(event['parents']) > 1000 or
                any(not isinstance(p, str) or not re.fullmatch('[a-f0-9]{64}', p) for p in event['parents']) or
                sorted(set(event['parents'])) != event['parents']):
            raise ValueError('Invalid legacy reading event')
    elif event.get('schema_version') == 2:
        if set(event) != {'schema_version', 'request_id', 'object_type', 'object_id', 'field', 'value',
                          'device_id', 'device_sequence', 'operation_at', 'committed_at', 'context_version'}:
            raise ValueError('Invalid state event fields')
        validate_value(event['object_type'], event['object_id'], event['field'], event['value'])
        if (not isinstance(event['device_id'], str) or not re.fullmatch('[a-f0-9]{32}', event['device_id']) or
                type(event['device_sequence']) is not int or event['device_sequence'] < 1 or
                not valid_time(event['operation_at']) or not valid_time(event['committed_at']) or
                event['committed_at'] < event['operation_at'] or not isinstance(event['context_version'], str) or
                not re.fullmatch('[a-f0-9]{64}', event['context_version'])):
            raise ValueError('Invalid state event clock')
    else:
        raise ValueError('Unsupported state event schema')
    if not isinstance(event['request_id'], str) or not re.fullmatch('[a-f0-9]{32}', event['request_id']):
        raise ValueError('Invalid state request ID')


def parts(event):
    if event['schema_version'] == 1:
        return 'card', event['card_id'], 'reading', event['is_read']
    return event['object_type'], event['object_id'], event['field'], event['value']


def check_set(events):
    requests = {}
    for key, event in events.items():
        validate(event, key)
        if requests.setdefault(event['request_id'], key) != key:
            raise ValueError('Request ID has different event content')
        if event['schema_version'] == 1:
            if any(p in events and parts(events[p])[:3] != parts(event)[:3] for p in event['parents']):
                raise ValueError('Legacy reading event references another object')


def load(root):
    events = {}
    for directory in ('storage/state/events', 'storage/reading-state/events'):
        for path in (Path(root) / directory).glob('*.json'):
            if path.is_symlink() or path.stat().st_size > 100000:
                raise ValueError('Invalid state event file')
            event = json.loads(path.read_text(encoding='utf-8'))
            # Validate the file before deduplicating it against the legacy directory.
            if path.stem in events and event != events[path.stem]:
                raise ValueError('State event integrity check failed')
            events[path.stem] = event
    check_set(events)
    return events


def projection(events, object_type, object_id, field):
    selected = {key: e for key, e in events.items() if parts(e)[:3] == (object_type, object_id, field)}
    modern = {key: e for key, e in selected.items() if e['schema_version'] == 2}
    if field == 'lifecycle':
        # Permanent removal is terminal for this identity. Recapture uses a new card_id.
        purged = {key: e for key, e in modern.items() if e['value']['state'] == 'purged'}
        if purged:
            modern = purged
    pending = False
    if modern:
        winner_id = max(modern, key=lambda key: (modern[key]['operation_at'], modern[key]['device_sequence'], modern[key]['device_id'], key))
    elif selected:
        parents = {p for e in selected.values() for p in e['parents']}
        heads = selected.keys() - parents
        pending = bool(parents - selected.keys())
        if not heads:
            raise ValueError('Invalid legacy reading ancestry')
        # Old data has no click timestamp. Preserve causal heads, break old ties deterministically.
        winner_id = max(heads)
    else:
        winner_id = None
    winner = selected.get(winner_id)
    return {'object_type': object_type, 'object_id': object_id, 'field': field,
            'value': parts(winner)[3] if winner and not pending else None,
            'operation_at': winner.get('operation_at') if winner else None,
            'event_id': winner_id, 'version': digest(sorted(selected)),
            'has_history': bool(selected), 'sync_pending': pending}


def store(root, events):
    folder = Path(root) / 'storage/state/events'
    folder.mkdir(parents=True, exist_ok=True)
    for key, event in events.items():
        target = folder / (key + '.json')
        if target.exists():
            if json.loads(target.read_text(encoding='utf-8')) != event:
                raise ValueError('Existing event was modified')
            continue
        temporary = folder / ('.' + uuid.uuid4().hex + '.tmp')
        try:
            with temporary.open('xb') as stream:
                stream.write(encoded(event)); stream.flush(); os.fsync(stream.fileno())
            os.replace(temporary, target)
        finally:
            temporary.unlink(missing_ok=True)


def device(root):
    path = Path(root) / 'storage/runtime/state-device.json'
    if path.exists():
        value = json.loads(path.read_text(encoding='utf-8'))
        if not re.fullmatch('[a-f0-9]{32}', value.get('device_id', '')):
            raise ValueError('Invalid local device identity')
        return value
    return {'device_id': uuid.uuid4().hex, 'sequence': 0, 'last_operation_at': BASELINE}


def prepare(root, object_type, object_id, field, value, request_id, context_version=None, operation_at=None):
    with locked(root):
        return _prepare(root, load(root), object_type, object_id, field, value,
                        request_id, context_version, operation_at)


def _prepare(root, events, object_type, object_id, field, value, request_id,
             context_version, operation_at=None):
    validate_value(object_type, object_id, field, value)
    if not isinstance(request_id, str) or not re.fullmatch('[a-f0-9]{32}', request_id):
        raise ValueError('Invalid request ID')
    for key, event in events.items():
        if event['request_id'] == request_id:
            if parts(event) != (object_type, object_id, field, value):
                raise StateConflict('Request ID already used for another operation')
            return key, event
    reservation = Path(root) / 'storage/runtime/state-pending' / (request_id + '.json')
    if reservation.exists():
        event = json.loads(reservation.read_text(encoding='utf-8'))
        validate(event, digest(event))
        if parts(event) != (object_type, object_id, field, value):
            raise StateConflict('Request ID already reserved for another operation')
        return digest(event), event
    current = projection(events, object_type, object_id, field)
    local = device(root)
    sequence = local['sequence'] + 1
    # Also advance past events already observed from the other device when its clock was ahead.
    previous = max([local['last_operation_at']] + [e['operation_at'] for e in events.values() if e['schema_version'] == 2])
    clock = operation_at or timestamp()
    if not valid_time(clock):
        raise ValueError('Invalid operation timestamp')
    if operation_at is None and clock <= previous:
        clock = (datetime.strptime(previous, '%Y-%m-%dT%H:%M:%S.%fZ') + timedelta(microseconds=1)).strftime('%Y-%m-%dT%H:%M:%S.%fZ')
    local.update(sequence=sequence, last_operation_at=max(clock, local['last_operation_at']))
    json_write(Path(root) / 'storage/runtime/state-device.json', local)
    event = {'schema_version': 2, 'request_id': request_id, 'object_type': object_type,
             'object_id': object_id, 'field': field, 'value': value, 'device_id': local['device_id'],
             'device_sequence': sequence, 'operation_at': clock, 'committed_at': clock,
             'context_version': context_version or current['version']}
    validate(event, digest(event))
    json_write(reservation, event)
    return digest(event), event


def _publish(root, events, key, event):
    combined = events | {key: event}
    check_set(combined)
    store(root, {key: event})
    (Path(root) / 'storage/runtime/state-pending' / (event['request_id'] + '.json')).unlink(missing_ok=True)
    return combined


def publish(root, event):
    key = digest(event)
    validate(event, key)
    with locked(root):
        _publish(root, load(root), key, event)
    return key


def record(root, object_type, object_id, field, value, request_id, context_version=None):
    key, event = prepare(root, object_type, object_id, field, value, request_id, context_version)
    publish(root, event)
    return key


def record_with_projection(root, object_type, object_id, field, value, request_id,
                           context_version=None, *, require_active=False):
    with locked(root):
        events = load(root)
        if require_active:
            lifecycle = projection(events, 'card', object_id, 'lifecycle')['value']
            if lifecycle and lifecycle['state'] != 'active':
                raise KeyError(object_id)
        key, event = _prepare(root, events, object_type, object_id, field, value,
                              request_id, context_version)
        events = _publish(root, events, key, event)
        return projection(events, object_type, object_id, field)


def export_events(root, include_receipts=False):
    with locked(root):
        result = {'schema_version': 2, 'events': load(root)}
        if include_receipts:
            result['receipts'] = receipts(root)
        return result


def import_events(root, bundle):
    if (not isinstance(bundle, dict) or set(bundle) - {'schema_version', 'events', 'receipts'} or
            not {'schema_version', 'events'} <= set(bundle) or bundle['schema_version'] not in (1, 2) or not isinstance(bundle['events'], dict)):
        raise ValueError('Invalid state bundle')
    check_set(bundle['events'])
    incoming = bundle.get('receipts', {})
    if not isinstance(incoming, dict):
        raise ValueError('Invalid receipts')
    for device_id, applied in incoming.items():
        if not isinstance(device_id, str) or not re.fullmatch('[a-f0-9]{32}', device_id) or not isinstance(applied, dict):
            raise ValueError('Invalid receipt device')
        for key, date in applied.items():
            if not isinstance(key, str) or not re.fullmatch('[a-f0-9]{64}', key) or not valid_time(date):
                raise ValueError('Invalid receipt')
    with locked(root):
        existing = load(root)
        combined = existing | bundle['events']
        check_set(combined)
        previous = receipts(root)
        for device_id, applied in incoming.items():
            if any(key in previous.get(device_id, {}) and previous[device_id][key] != date for key, date in applied.items()):
                raise ValueError('Immutable receipt was modified')
        store(root, bundle['events'])
        for device_id, applied in incoming.items():
            for key, date in applied.items():
                path = Path(root) / 'storage/state/receipts' / device_id / (key + '.json')
                if not path.exists():
                    json_write(path, {'schema_version': 1, 'device_id': device_id, 'event_id': key, 'applied_at': date})
        return {'imported': len(combined) - len(existing), 'total': len(combined)}


def business(root):
    with locked(root):
        events = load(root)
        dimensions = {parts(e)[:3] for e in events.values()}
        return [projection(events, *key) for key in sorted(dimensions)]


def lifecycle(root):
    return {row['object_id']: row for row in business(root) if row['field'] == 'lifecycle'}


def acknowledge(root, event_id):
    with locked(root):
        events = load(root)
        if event_id not in events:
            raise ValueError('Cannot acknowledge unknown event')
        local = device(root)
        json_write(Path(root) / 'storage/runtime/state-device.json', local)
        path = Path(root) / 'storage/state/receipts' / local['device_id'] / (event_id + '.json')
        if not path.exists():
            json_write(path, {'schema_version': 1, 'device_id': local['device_id'],
                              'event_id': event_id, 'applied_at': timestamp()})


def receipts(root):
    result = {}
    for path in (Path(root) / 'storage/state/receipts').glob('*/*.json'):
        value = json.loads(path.read_text(encoding='utf-8'))
        if (set(value) != {'schema_version', 'device_id', 'event_id', 'applied_at'} or value['schema_version'] != 1 or
                path.parent.name != value['device_id'] or path.stem != value['event_id'] or
                not re.fullmatch('[a-f0-9]{32}', value['device_id']) or not re.fullmatch('[a-f0-9]{64}', value['event_id']) or
                not valid_time(value['applied_at'])):
            raise ValueError('Invalid state receipt')
        result.setdefault(value['device_id'], {})[value['event_id']] = value['applied_at']
    return result
