"""Local read snapshots. Preparation is explicit; all consumer operations are read-only."""
from __future__ import annotations

import hashlib
import re
import shutil
from pathlib import Path
from uuid import uuid4

from . import graph, state_manager
from .common import contains_reference, digest, document, inside, json_read, json_write, mutation, now

TEXT_LIMIT = 2_000_000


class SnapshotUnavailable(ValueError):
    pass


def file_sha256(path):
    checksum = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            checksum.update(chunk)
    return checksum.hexdigest()


def _card_path(root, value):
    if not isinstance(value, str) or not re.fullmatch(
            r'(?:robotics|llm|papers|tools)/[a-z0-9]+(?:-[a-z0-9]+)*\.md', value):
        raise SnapshotUnavailable('Invalid canonical card path')
    return inside(root, value)


def _topic_summary_path(root, value):
    if not isinstance(value, str) or not re.fullmatch(
            r'reports/[a-z0-9]+(?:-[a-z0-9]+)*\.md', value):
        raise SnapshotUnavailable('Invalid topic summary path')
    return inside(root, value)


def _source_path(root, value):
    target = inside(root, value)
    parts = target.relative_to(Path(root).resolve()).parts
    if (len(parts) < 3 or parts[0] != 'storage' or
            parts[1] not in ('posts', 'web', 'repositories') or
            any(part.startswith('.') or part == 'mirror.git' for part in parts) or not target.is_file()):
        raise ValueError('Unsupported archived source: ' + str(value))
    return target


def source_entries(root, card):
    """List explicitly archived source files without hashing their contents."""
    result = []
    for manifest_path in card['metadata']['archive_manifests']:
        manifest_file = _source_path(root, manifest_path)
        manifest = json_read(manifest_file)
        if manifest.get('complete') is not True or manifest.get('local_content_retained') is False:
            raise ValueError('Archive is incomplete: ' + manifest_path)
        entries = []
        if manifest.get('content'):
            entries.append({'path': manifest['content']})
        entries.extend(manifest.get('readmes', []))
        entries.extend(manifest.get('media', []))
        if manifest.get('kind') == 'web':
            # The existing web archiver writes page.html beside its content.md.
            entries.append({'path': (manifest_file.parent / 'page.html').relative_to(root).as_posix()})
        for entry in entries:
            path = _source_path(root, entry['path'])
            result.append({'path': path.relative_to(Path(root).resolve()).as_posix(),
                           'name': path.name, 'sha256': entry.get('sha256')})
    return result


def source_files(root, card):
    """Only files explicitly belonging to reviewed archives; never scan a storage tree."""
    result = {}
    for entry in source_entries(root, card):
        source_path = entry['path']
        path = _source_path(root, source_path)
        actual = file_sha256(path)
        if entry.get('sha256') and entry['sha256'] != actual:
            raise ValueError('Archived source checksum mismatch: ' + source_path)
        result[source_path] = actual
    return result


def topic_summaries(root, cards):
    root = Path(root).resolve()
    folder = root / 'reports'
    if not folder.is_dir():
        return []
    card_paths = {card['path'] for card in cards}
    blocked_paths = {row['value']['path'] for row in state_manager.blocked_cards(root).values()}
    known_card_paths = card_paths | blocked_paths
    result = []
    for path in sorted(folder.glob('*.md')):
        if path.is_symlink() or not path.is_file():
            continue
        text = path.read_text(encoding='utf-8-sig')
        match = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)', text, re.S)
        if not match:
            continue
        import yaml
        metadata = yaml.safe_load(match[1])
        if not isinstance(metadata, dict):
            continue
        if metadata.get('record_kind') != 'topic_summary' or metadata.get('reader_include') is not True:
            continue
        relative_path = path.relative_to(root).as_posix()
        _topic_summary_path(root, relative_path)
        related_cards = metadata.get('related_cards')
        if (not isinstance(related_cards, list) or not related_cards or
                any(not isinstance(card_path, str) or card_path not in known_card_paths
                    for card_path in related_cards)):
            continue
        if path.stat().st_size > TEXT_LIMIT:
            raise ValueError('Topic summary exceeds the 2,000,000-byte text limit: ' + relative_path)
        result.append({
            'id': path.stem,
            'path': relative_path,
            'sha256': file_sha256(path),
            'metadata': metadata,
            'text': text,
        })
    return result


def prepare(root):
    """Build a local browsing snapshot without fetching, indexing, or publishing to Git."""
    root = Path(root).resolve()
    base = root / 'storage/read-releases'
    snapshot_id = uuid4().hex
    folder = base / snapshot_id
    activated = False
    with mutation(root):
        try:
            documents = graph.cards(root)
            if len(documents) > 1000:
                raise ValueError('Reader snapshots support at most 1000 reviewed cards')
            summaries = topic_summaries(root, documents)
            data = graph.graph_data(documents)
            data.update(read_only=True, snapshot_id=snapshot_id, topic_summaries=summaries)
            files, sources, original_sources, original_manifests = {}, {}, {}, {}
            for card in documents:
                original = _card_path(root, card['path'])
                if original.stat().st_size > TEXT_LIMIT:
                    raise ValueError('Card exceeds the 2,000,000-byte text limit: ' + card['path'])
                target = folder / 'cards' / card['path']
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(original, target)
                if file_sha256(target) != card['sha256']:
                    raise ValueError('Card changed during snapshot preparation: ' + card['path'])
                copied_meta, copied_body = document(target)
                if copied_meta != card['metadata'] or copied_body != card['text']:
                    raise ValueError('Card content changed while scanning: ' + card['path'])
                files[target.relative_to(folder).as_posix()] = card['sha256']
                card['sources'] = []
                for manifest_path in card['metadata']['archive_manifests']:
                    checksum = file_sha256(_source_path(root, manifest_path))
                    if manifest_path in original_manifests and original_manifests[manifest_path] != checksum:
                        raise ValueError('Archive manifest changed during preparation: ' + manifest_path)
                    original_manifests[manifest_path] = checksum
                for source_path, checksum in source_files(root, card).items():
                    original_sources[source_path] = checksum
                    source_id = digest(source_path)[:32]
                    if source_id not in sources:
                        source = _source_path(root, source_path)
                        local = 'sources/' + source_id + source.suffix.lower()
                        destination = folder / local
                        destination.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copyfile(source, destination)
                        if file_sha256(destination) != checksum:
                            raise ValueError('Source changed during copy: ' + source_path)
                        files[local] = checksum
                        sources[source_id] = {'id': source_id, 'name': source.name,
                                              'file': local, 'sha256': checksum,
                                              'size': destination.stat().st_size}
                    card['sources'].append({'id': source_id, 'name': sources[source_id]['name']})
            for summary in summaries:
                target = folder / 'topic-summaries' / summary['path']
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(_topic_summary_path(root, summary['path']), target)
                if file_sha256(target) != summary['sha256']:
                    raise ValueError('Topic summary changed during snapshot preparation: ' + summary['path'])
                summary['file'] = target.relative_to(folder).as_posix()
                files[summary['file']] = summary['sha256']
            json_write(folder / 'graph.json', data)
            files['graph.json'] = file_sha256(folder / 'graph.json')
            manifest = {'schema_version': 1, 'snapshot_id': snapshot_id, 'created_at': now(),
                        'phase': 'local_reader_snapshot', 'files': files, 'sources': sources,
                        'documents': [{'id': c['id'], 'path': c['path'], 'sha256': c['sha256']}
                                      for c in documents],
                        'topic_summaries': [{'id': summary['id'], 'path': summary['path'],
                                             'sha256': summary['sha256']} for summary in summaries],
                        'source_scope': 'archived_text_and_attachments; repository_mirrors_remain_local'}
            json_write(folder / 'manifest.json', manifest)
            # Syncthing and other processes need not obey .memory.lock. Recheck originals.
            for card in documents:
                if file_sha256(_card_path(root, card['path'])) != card['sha256']:
                    raise ValueError('Card changed before activation: ' + card['path'])
            for source_path, checksum in original_sources.items():
                if file_sha256(_source_path(root, source_path)) != checksum:
                    raise ValueError('Source changed before activation: ' + source_path)
            for manifest_path, checksum in original_manifests.items():
                if file_sha256(_source_path(root, manifest_path)) != checksum:
                    raise ValueError('Archive manifest changed before activation: ' + manifest_path)
            for summary in summaries:
                if file_sha256(_topic_summary_path(root, summary['path'])) != summary['sha256']:
                    raise ValueError('Topic summary changed before activation: ' + summary['path'])
            json_write(base / 'active.json', {'snapshot_id': snapshot_id,
                                            'manifest_sha256': file_sha256(folder / 'manifest.json')})
            activated = True
            return {'status': 'ready', 'snapshot_id': snapshot_id, 'cards': len(documents),
                    'sources': len(sources), 'index_built': False, 'remote_published': False}
        finally:
            if not activated and folder.exists():
                # Only remove the candidate directory created by this invocation.
                if folder.resolve().parent != base.resolve() or folder.name != snapshot_id:
                    raise ValueError('Unsafe snapshot cleanup target')
                shutil.rmtree(folder)


class Snapshot:
    def __init__(self, root, *, check_lifecycle=True):
        self.root = Path(root).resolve()
        try:
            pointer = json_read(self.root / 'storage/read-releases/active.json')
            self.id = pointer['snapshot_id']
            if not isinstance(self.id, str) or not re.fullmatch('[a-f0-9]{32}', self.id):
                raise SnapshotUnavailable('Invalid reader snapshot identity')
            self.folder = inside(self.root, 'storage/read-releases/' + self.id)
            manifest_path = inside(self.folder, 'manifest.json')
            if file_sha256(manifest_path) != pointer['manifest_sha256']:
                raise SnapshotUnavailable('Reader manifest checksum mismatch')
            self.manifest = json_read(manifest_path)
            if self.manifest['schema_version'] != 1 or self.manifest['snapshot_id'] != self.id:
                raise SnapshotUnavailable('Unsupported reader manifest')
            self.data = json_read(self.file('graph.json'))
            self.documents = {c['path']: c['sha256'] for c in self.manifest['documents']}
            if {c['path']: c['sha256'] for c in self.data['cards']} != self.documents:
                raise SnapshotUnavailable('Reader card inventory mismatch')
            summaries = self.data.get('topic_summaries', [])
            inventory = {summary['path']: summary['sha256'] for summary in summaries}
            if inventory != {summary['path']: summary['sha256']
                             for summary in self.manifest.get('topic_summaries', [])}:
                raise SnapshotUnavailable('Reader topic summary inventory mismatch')
            for summary in summaries:
                if file_sha256(self.file(summary['file'])) != summary['sha256']:
                    raise SnapshotUnavailable('Reader topic summary checksum mismatch: ' + summary['path'])
            if check_lifecycle:
                self.check_current()
        except SnapshotUnavailable:
            raise
        except (OSError, ValueError, KeyError, TypeError) as error:
            raise SnapshotUnavailable('Prepare a complete reader snapshot first') from error

    def file(self, name):
        path = inside(self.folder, name)
        expected = self.manifest['files'].get(name)
        if expected is None or file_sha256(path) != expected:
            raise SnapshotUnavailable('Reader file checksum mismatch: ' + name)
        return path

    def check_current(self):
        from . import state_store
        try:
            # Browsing uses its immutable checked snapshot while production edits
            # working files; lifecycle events mask deleted cards as soon as they arrive.
            rows = state_store.business(self.root)
            lifecycle = [row for row in rows
                         if row['object_type'] == 'card' and row['field'] == 'lifecycle']
            self.lifecycle_event_ids = sorted(row['event_id'] for row in lifecycle)
            self.blocked_cards = {row['object_id']: row for row in lifecycle
                                  if row['value']['state'] != 'active'}
            return self.blocked_cards
        except (OSError, ValueError) as error:
            raise SnapshotUnavailable('Lifecycle state is unavailable') from error

    def card(self, card_id):
        for card in self.data['cards']:
            if card['id'] == card_id:
                return card
        raise KeyError(card_id)

    def source(self, source_id):
        if not re.fullmatch('[a-f0-9]{32}', source_id):
            raise KeyError(source_id)
        source = self.manifest['sources'][source_id]
        return self.file(source['file']), source

    def search(self, query, high_level_keywords=None, low_level_keywords=None, top_k=10):
        high = [] if high_level_keywords is None else high_level_keywords
        low = [] if low_level_keywords is None else low_level_keywords
        if (not isinstance(query, str) or not 1 <= len(query) <= 2000 or
                type(top_k) is not int or not 1 <= top_k <= 50 or
                any(not isinstance(values, list) or len(values) > 30 or
                    any(not isinstance(value, str) for value in values) for values in (high, low))):
            raise ValueError('Invalid search parameters')
        card_ids = {card['id'] for card in self.data['cards']}
        if card_ids.intersection(self.check_current()):
            raise SnapshotUnavailable('A lifecycle request blocks semantic search until the index is updated')
        active = graph.index_status(self.root).get('active') or {}
        revision = active.get('revision', '')
        if (active.get('status') != 'processed' or not re.fullmatch('[a-f0-9]{64}', revision) or
                active.get('embedding_model') not in ('bge-m3', 'bge-m3:latest') or
                active.get('embedding_dim') != 1024 or
                {d['path']: d['sha256'] for d in active.get('documents', [])} != self.documents):
            raise SnapshotUnavailable('LightRAG does not match the reader snapshot; no index was rebuilt')
        result = graph.retrieve(query, high, low, top_k, expected_revision=revision)
        if result.get('revision') != revision or result.get('generation_enabled') is not False:
            raise SnapshotUnavailable('Unverified LightRAG response; update the local adapter')
        if card_ids.intersection(self.check_current()):
            raise SnapshotUnavailable('A lifecycle request arrived during semantic search')
        return {**result, 'snapshot_id': self.id}


def status(root):
    try:
        snapshot = Snapshot(root)
        return {'status': 'ready', 'role': 'reader', 'snapshot_id': snapshot.id,
                'cards': len(snapshot.documents), 'index_status': 'not_checked',
                'remote_published': False, 'phase': 'P1'}
    except SnapshotUnavailable as error:
        return {'status': 'unavailable', 'role': 'reader', 'message': str(error), 'phase': 'P1'}


def purge_snapshots(root, card_paths):
    """Called under the producer write lock, after the active index excludes deleted cards."""
    from . import notes

    root = Path(root).resolve()
    for path in card_paths:
        if _card_path(root, path).exists():
            raise ValueError('A card was restored; do not purge its reader snapshots: ' + path)
    base = root / 'storage/read-releases'
    if not base.exists():
        notes.purge(root, card_paths)
        return []
    pending_path = base / 'purge-pending.json'
    pending = json_read(pending_path) if pending_path.exists() else {}
    if not isinstance(pending, dict):
        raise ValueError('Invalid reader purge journal')
    for snapshot_id, entry in list(pending.items()):
        if not re.fullmatch('[a-f0-9]{32}', snapshot_id):
            raise ValueError('Invalid reader purge journal entry')
        if isinstance(entry, list):  # Older journal format.
            documents, references = entry, []
        elif isinstance(entry, dict) and set(entry) == {'documents', 'references'}:
            documents, references = entry['documents'], entry['references']
        else:
            raise ValueError('Invalid reader purge journal entry')
        if (not isinstance(documents, list) or not isinstance(references, list) or
                any(not isinstance(path, str) for path in documents + references)):
            raise ValueError('Invalid reader purge journal entry')
        for path in documents + references:
            _card_path(root, path)
        if set(documents + references).intersection(card_paths) and not (base / snapshot_id).exists():
            pending.pop(snapshot_id)
    matches = []
    for folder in base.iterdir():
        if not folder.is_dir():
            continue
        if folder.is_symlink() or folder.resolve().parent != base.resolve() or not re.fullmatch('[a-f0-9]{32}', folder.name):
            raise ValueError('Unsafe reader snapshot directory')
        if folder.name in pending:
            entry = pending[folder.name]
            documents = set(entry if isinstance(entry, list) else entry['documents'])
            references = set() if isinstance(entry, list) else set(entry['references'])
        else:
            manifest = json_read(folder / 'manifest.json')
            documents = {d['path'] for d in manifest['documents']}
            references = set()
        referenced = set(card_paths) if contains_reference(folder, card_paths) else set()
        if documents.intersection(card_paths) or referenced or references.intersection(card_paths):
            matches.append(folder)
            pending[folder.name] = {'documents': sorted(documents),
                                    'references': sorted(references | referenced)}
    if not matches:
        if pending_path.exists():
            if pending:
                json_write(pending_path, pending)
            else:
                pending_path.unlink()
        notes.purge(root, card_paths)
        return []
    # A partial rmtree can remove manifest.json before a Windows sharing failure.
    # Persist only identities/paths first so retry can finish without reading deleted metadata.
    json_write(pending_path, pending)
    pointer_path = base / 'active.json'
    if pointer_path.exists():
        pointer = json_read(pointer_path)
        if pointer['snapshot_id'] in {folder.name for folder in matches}:
            # Its canonical cards no longer exist; this snapshot already fails closed.
            pointer_path.unlink()
    for folder in matches:
        shutil.rmtree(folder)
        pending.pop(folder.name)
        json_write(pending_path, pending)
    if not pending:
        pending_path.unlink()
    notes.purge(root, card_paths)
    return [folder.name for folder in matches]
