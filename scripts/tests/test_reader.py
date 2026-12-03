"""Reader isolation and archive-policy regressions using disposable local fixtures."""
import asyncio
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import threading
from subprocess import CompletedProcess
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aimemory import archive, common, graph, notes, reader, state_manager, state_store
import reader_mcp_server
import reader_server
import viewer_server


class ReaderTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        for category in common.CATEGORIES:
            (self.root / category).mkdir()
        self.source = self.root / 'storage/web/example/v1'
        self.source.mkdir(parents=True)
        (self.source / 'content.md').write_text('Original evidence', encoding='utf-8')
        (self.source / 'page.html').write_text('<script>alert(1)</script>original', encoding='utf-8')
        common.json_write(self.source / 'manifest.json', {
            'kind': 'web', 'complete': True, 'content': 'storage/web/example/v1/content.md'})
        self.card = self.root / 'tools/example.md'
        common.write(self.card, common.markdown({
            'record_kind': 'knowledge_card', 'card_id': 'example', 'type': 'web',
            'status': 'processed', 'graph_include': True,
            'archive_manifests': ['storage/web/example/v1/manifest.json']},
            '# Example\n\nReviewed evidence\n\n```knowledge-graph\n' + json.dumps({
                'nodes': [{'id': 'project:example', 'label': 'Example', 'type': 'project'}],
                'edges': []}) + '\n```'))

    def prepare(self):
        with patch.object(graph, 'api', side_effect=AssertionError('Preparation must not call LightRAG')):
            return reader.prepare(self.root)

    def tree_hashes(self):
        return {p.relative_to(self.root).as_posix(): reader.file_sha256(p)
                for p in self.root.rglob('*') if p.is_file()}

    def test_prepare_copies_sources_and_preserves_formal_inputs(self):
        before = {p: p.read_bytes() for p in (self.card, self.source / 'content.md', self.source / 'manifest.json')}
        result = self.prepare()
        snapshot = reader.Snapshot(self.root)
        self.assertEqual(result['status'], 'ready')
        self.assertFalse(result['remote_published'])
        self.assertFalse(result['index_built'])
        self.assertEqual(len(snapshot.manifest['sources']), 2)
        for original, content in before.items():
            self.assertEqual(original.read_bytes(), content)
        for source in snapshot.manifest['sources'].values():
            self.assertEqual(reader.file_sha256(snapshot.file(source['file'])), source['sha256'])
        self.assertFalse((self.root / 'storage/.memory.lock').exists())

    def test_sources_are_independent_copies_and_shared_archives_are_deduplicated(self):
        second = self.root / 'tools/second.md'
        common.write(second, self.card.read_text(encoding='utf-8').replace('card_id: example', 'card_id: second'))
        self.prepare()
        snapshot = reader.Snapshot(self.root)
        self.assertEqual(len(snapshot.documents), 2)
        self.assertEqual(len(snapshot.manifest['sources']), 2)
        (self.source / 'content.md').unlink()
        saved = next(s for s in snapshot.manifest['sources'].values() if s['name'] == 'content.md')
        self.assertEqual(snapshot.file(saved['file']).read_text(), 'Original evidence')

    def test_failed_preparation_preserves_active_snapshot_and_cleans_candidate(self):
        self.prepare()
        active = self.root / 'storage/read-releases/active.json'
        original = active.read_bytes()
        (self.source / 'page.html').unlink()
        with self.assertRaises(ValueError):
            self.prepare()
        self.assertEqual(active.read_bytes(), original)
        self.assertEqual(len(list(active.parent.iterdir())), 2)
        self.assertFalse((self.root / 'storage/.memory.lock').exists())

    def test_manifest_and_data_tampering_fail_closed(self):
        self.prepare()
        snapshot = reader.Snapshot(self.root)
        graph_path = snapshot.folder / 'graph.json'
        graph_path.write_text('{}', encoding='utf-8')
        with self.assertRaises(reader.SnapshotUnavailable):
            reader.Snapshot(self.root)

    def test_snapshot_remains_available_while_source_changes_until_reprepared(self):
        self.prepare()
        original = self.card.read_bytes()
        expected_sha = reader.Snapshot(self.root).card('example')['sha256']
        self.card.write_bytes(original + b'changed')
        snapshot = reader.Snapshot(self.root)
        self.assertEqual(snapshot.card('example')['sha256'], expected_sha)
        self.card.unlink()
        self.assertEqual(reader.Snapshot(self.root).card('example')['sha256'], expected_sha)
        result = self.prepare()
        self.assertEqual(result['cards'], 0)
        self.assertEqual(reader.Snapshot(self.root).data['nodes'], [])

    def test_oversized_card_does_not_activate(self):
        with self.card.open('ab') as stream:
            stream.write(b'x' * reader.TEXT_LIMIT)
        with self.assertRaisesRegex(ValueError, 'text limit'):
            self.prepare()
        self.assertFalse((self.root / 'storage/read-releases/active.json').exists())

    def test_unreviewed_capture_and_removed_history_are_not_publishable(self):
        common.write(self.root / 'tools/capture.md', common.markdown(
            {'status': 'processed', 'type': 'web'}, '# Unreviewed raw capture'))
        self.prepare()
        self.assertEqual(len(reader.Snapshot(self.root).documents), 1)
        manifest = common.json_read(self.source / 'manifest.json')
        manifest['local_content_retained'] = False
        common.json_write(self.source / 'manifest.json', manifest)
        with self.assertRaisesRegex(ValueError, '归档不完整'):
            self.prepare()

    def test_reader_status_and_rendering_do_not_write(self):
        self.prepare()
        before = self.tree_hashes()
        snapshot = reader.Snapshot(self.root)
        self.assertEqual(reader.status(self.root)['status'], 'ready')
        self.assertIn('const readOnly=data.read_only===true', graph.render_graph(snapshot.data))
        snapshot.card('example')
        self.assertEqual(before, self.tree_hashes())

    def test_search_requires_exact_processed_corpus_and_guards_revision(self):
        self.prepare()
        snapshot = reader.Snapshot(self.root)
        active = {'status': 'processed', 'revision': 'a' * 64,
                  'embedding_model': 'bge-m3', 'embedding_dim': 1024,
                  'documents': snapshot.manifest['documents']}
        with patch.object(graph, 'index_status', return_value={'active': active}), \
                patch.object(graph, 'retrieve', return_value={
                    'revision': 'a' * 64, 'generation_enabled': False}) as retrieve:
            self.assertEqual(snapshot.search('evidence')['snapshot_id'], snapshot.id)
            self.assertEqual(retrieve.call_args.kwargs['expected_revision'], 'a' * 64)
        active['documents'] = []
        with patch.object(graph, 'index_status', return_value={'active': active}), \
                patch.object(graph, 'retrieve') as retrieve:
            with self.assertRaises(reader.SnapshotUnavailable):
                snapshot.search('evidence')
            retrieve.assert_not_called()

    def test_reader_search_rejects_wrong_backend_revision_and_generation(self):
        self.prepare()
        snapshot = reader.Snapshot(self.root)
        active = {'status': 'processed', 'revision': 'a' * 64,
                  'embedding_model': 'bge-m3', 'embedding_dim': 1024,
                  'documents': snapshot.manifest['documents']}
        for result in ({'revision': 'b' * 64, 'generation_enabled': False},
                       {'revision': 'a' * 64, 'generation_enabled': True}):
            with self.subTest(result=result), patch.object(graph, 'index_status', return_value={'active': active}), \
                    patch.object(graph, 'retrieve', return_value=result):
                with self.assertRaises(reader.SnapshotUnavailable):
                    snapshot.search('evidence')

    def test_reader_search_stops_when_snapshot_contains_a_deleted_card(self):
        self.prepare()
        snapshot = reader.Snapshot(self.root)
        state_store.record(self.root, 'card', 'example', 'lifecycle', {
            'state': 'trashed', 'path': 'tools/example.md',
            'sha256': snapshot.documents['tools/example.md'], 'delete_id': 'a' * 32,
        }, 'b' * 32)
        with patch.object(graph, 'index_status') as index_status, patch.object(graph, 'retrieve') as retrieve:
            with self.assertRaisesRegex(reader.SnapshotUnavailable, 'lifecycle request'):
                snapshot.search('evidence')
            index_status.assert_not_called()
            retrieve.assert_not_called()

    def test_search_limits_preserved_without_contacting_backend(self):
        self.prepare()
        snapshot = reader.Snapshot(self.root)
        for args in ({'query': ''}, {'query': 'a' * 2001}, {'query': 'q', 'top_k': 51},
                     {'query': 'q', 'high_level_keywords': ['x'] * 31},
                     {'query': 'q', 'low_level_keywords': 'text'}):
            with self.subTest(args=args), patch.object(graph, 'index_status') as backend:
                with self.assertRaises(ValueError):
                    snapshot.search(**args)
                backend.assert_not_called()

    def test_reader_mcp_limits_writes_to_personal_reading_metadata(self):
        tools = asyncio.run(reader_mcp_server.mcp.list_tools())
        self.assertEqual({tool.name for tool in tools}, {
            'knowledge_status', 'list_knowledge_cards', 'read_knowledge_card',
            'read_archived_text', 'search_knowledge', 'get_reading_states', 'set_reading_state', 'get_state_status'})
        self.assertEqual([tool.name for tool in tools if not tool.annotations.readOnlyHint], ['set_reading_state'])

    def test_purge_cleans_reader_copies_but_preserves_unrelated_snapshot_and_sources(self):
        self.prepare()
        deleted_snapshot = reader.Snapshot(self.root).folder
        self.card.unlink()
        self.prepare()
        surviving_snapshot = reader.Snapshot(self.root).folder
        referenced_snapshot = self.root / 'storage/read-releases' / ('f' * 32)
        reference = referenced_snapshot / 'cards/tools/other.md'
        common.write(reference, '# Other\n\n## Related Projects\n- tools/example.md\n')
        common.json_write(referenced_snapshot / 'manifest.json', {
            'documents': [{'id': 'other', 'path': 'tools/other.md', 'sha256': '0' * 64}]})
        with common.mutation(self.root):
            removed = reader.purge_snapshots(self.root, {'tools/example.md'})
        self.assertEqual(set(removed), {deleted_snapshot.name, referenced_snapshot.name})
        self.assertFalse(deleted_snapshot.exists())
        self.assertFalse(referenced_snapshot.exists())
        self.assertTrue(surviving_snapshot.exists())
        self.assertTrue((self.source / 'content.md').exists())

    def test_purge_refuses_restored_card(self):
        self.prepare()
        before = self.tree_hashes()
        with self.assertRaisesRegex(ValueError, 'restored'):
            reader.purge_snapshots(self.root, {'tools/example.md'})
        self.assertEqual(before, self.tree_hashes())

    def test_partial_reader_purge_can_retry_after_manifest_was_removed(self):
        self.prepare()
        snapshot = reader.Snapshot(self.root)
        self.card.unlink()
        def interrupted(folder):
            (folder / 'manifest.json').unlink()
            raise PermissionError('Windows file is open')
        with patch.object(reader.shutil, 'rmtree', side_effect=interrupted):
            with self.assertRaises(PermissionError):
                reader.purge_snapshots(self.root, {'tools/example.md'})
        self.assertTrue((snapshot.folder.parent / 'purge-pending.json').exists())
        self.assertEqual(reader.purge_snapshots(self.root, {'tools/example.md'}), [snapshot.id])
        self.assertFalse(snapshot.folder.exists())
        self.assertFalse((snapshot.folder.parent / 'purge-pending.json').exists())

    def test_existing_permanent_purge_includes_reader_snapshots(self):
        self.prepare()
        snapshot = reader.Snapshot(self.root)
        self.card.unlink()
        trash = self.root / 'storage/trash'
        manifest_path = trash / ('b' * 32) / 'manifest.json'
        common.json_write(manifest_path, {'id': 'b' * 32, 'status': 'completed',
                                         'source_path': 'tools/example.md', 'card_id': 'example', 'sha256': 'a' * 64})
        lock_path = self.root / 'storage/.memory.lock'
        lock_stream = lock_path.open('x')
        try:
            with patch.object(viewer_server, 'ROOT', self.root), patch.object(viewer_server, 'TRASH', trash), \
                    patch.object(viewer_server, 'LOCK_PATH', lock_path), \
                    patch.object(viewer_server, 'JOBS', self.root / 'storage/delete-jobs'), \
                    patch.object(viewer_server, 'AUDIT_LOG', self.root / 'storage/deletion-log.jsonl'), \
                    patch.object(viewer_server, 'inactive_snapshots_with_cards', return_value=[]), \
                    patch.object(viewer_server, 'append_audit'):
                jobs = {'job': {'id': 'job', 'operation': 'purge'}}
                viewer_server.run_purge(jobs, 'job', [manifest_path], lock_stream)
                final = jobs['job']
                self.assertEqual(final['status'], 'completed')
                self.assertEqual(final['cleaned_reader_snapshot_count'], 1)
                self.assertEqual(final['purged'][0]['source_path'], 'tools/example.md')
        finally:
            lock_stream.close()
        self.assertFalse(snapshot.folder.exists())
        self.assertFalse((self.root / 'storage/read-releases/active.json').exists())
        self.assertFalse(manifest_path.exists())
        rows = [json.loads(line) for line in (self.root / 'storage/deletion-log.jsonl').read_text(encoding='utf-8').splitlines()]
        self.assertTrue(any(row.get('status') == 'permanently_purged' for row in rows))

    def start_server(self):
        server = reader_server.make_server(self.root, 0)
        worker = threading.Thread(target=server.serve_forever)
        worker.start()
        def close():
            server.shutdown()
            server.server_close()
            worker.join(timeout=5)
        self.addCleanup(close)
        return f'http://127.0.0.1:{server.server_port}'

    def request(self, base, path, body=None, headers=None):
        request = Request(base + path, data=body, headers=headers or {})
        try:
            response = urlopen(request, timeout=5)
        except HTTPError as error:
            response = error
        with response:
            return response.code, response.headers, response.read()

    def test_http_reader_has_no_mutation_routes_or_inbox_access(self):
        self.prepare()
        base = self.start_server()
        before = self.tree_hashes()
        for path in ('/api/delete-card', '/api/trash/restore', '/api/trash/purge', '/api/shutdown'):
            self.assertEqual(self.request(base, path, b'{}')[0], 405)
        for path in ('/api/trash', '/api/delete-queue', '/source/inbox/private.md', '/api/v1/sources/../../secret'):
            self.assertEqual(self.request(base, path)[0], 404)
        self.assertEqual(self.request(base, '/api/v1/cards')[0], 200)
        self.assertEqual(self.request(base, '/source/tools/example.md')[0], 200)
        self.assertEqual(before, self.tree_hashes())

    def test_consumer_restore_request_moves_trash_event_back_to_active(self):
        card_id, delete_id = 'a' * 32, 'b' * 32
        self.card.write_text(self.card.read_text(encoding='utf-8').replace(
            'card_id: example', 'card_id: ' + card_id), encoding='utf-8')
        self.prepare()
        snapshot = reader.Snapshot(self.root)
        card = snapshot.card(card_id)
        state_store.record(self.root, 'card', card_id, 'lifecycle', {
            'state': 'trashed', 'path': card['path'], 'sha256': card['sha256'],
            'delete_id': delete_id, 'title': 'Example'}, 'c' * 32)
        trash_folder = self.root / 'storage/trash' / delete_id
        trash_folder.mkdir(parents=True)
        common.json_write(trash_folder / 'deletion.json', {
            'id': delete_id, 'card_id': card_id, 'status': 'completed',
            'source_path': card['path'], 'sha256': card['sha256'], 'title': 'Example'})
        self.card.unlink()
        base = self.start_server()

        code, _, body = self.request(base, '/api/v1/trash')
        self.assertEqual(code, 200)
        entry = json.loads(body)['entries'][0]
        self.assertEqual((entry['card_id'], entry['operation']), (card_id, 'trashed'))

        request = json.dumps({'operation': 'restore', 'card_id': card_id}).encode()
        headers = {'Content-Type': 'application/json'}
        code, _, body = self.request(base, '/api/v1/delete-request', request, headers)
        self.assertEqual(code, 202)
        restored = json.loads(body)
        self.assertEqual(restored['status'], 'pending_delivery')
        self.assertIn('event_id', restored)
        lifecycle = state_store.projection(state_store.load(self.root), 'card', card_id, 'lifecycle')
        self.assertEqual(lifecycle['value']['state'], 'active')
        self.assertEqual(lifecycle['value']['delete_id'], delete_id)
        plan = state_manager.plan_lifecycle(self.root)[0]
        self.assertEqual((plan['status'], plan['operation'], plan['payload']['id']),
                         ('action', 'restore', delete_id))

        code, _, body = self.request(base, '/api/v1/delete-request', request, headers)
        self.assertEqual(code, 202)
        self.assertEqual(json.loads(body)['event_id'], restored['event_id'])
        code, _, body = self.request(base, '/api/v1/trash')
        self.assertEqual(code, 200)
        self.assertEqual(json.loads(body)['entries'][0]['operation'], 'restore_pending')

        state_store.acknowledge(self.root, restored['event_id'])
        code, _, body = self.request(base, '/api/v1/trash')
        self.assertEqual(code, 200)
        self.assertEqual(json.loads(body)['entries'], [])

    def test_http_host_origin_html_isolation_and_deleted_snapshot(self):
        self.prepare()
        base = self.start_server()
        self.assertEqual(self.request(base, '/', headers={'Host': 'attacker.invalid'})[0], 403)
        self.assertEqual(self.request(base, '/', headers={'Origin': 'https://attacker.invalid'})[0], 403)
        snapshot = reader.Snapshot(self.root)
        source = next(s for s in snapshot.manifest['sources'].values() if s['name'] == 'page.html')
        code, headers, content = self.request(base, '/api/v1/sources/' + source['id'])
        self.assertEqual(code, 200)
        self.assertIn('sandbox', headers['Content-Security-Policy'])
        self.assertIn(b'original', content)
        state_store.record(self.root, 'card', 'example', 'lifecycle', {
            'state': 'trashed', 'path': 'tools/example.md', 'sha256': snapshot.card('example')['sha256'],
            'delete_id': 'd' * 32,
        }, 'a' * 32)
        self.card.unlink()
        for path, expected in (('/', 200), ('/api/v1/cards', 200), ('/source/tools/example.md', 404),
                               ('/api/v1/sources/' + source['id'], 404)):
            code, _, body = self.request(base, path)
            self.assertEqual(code, expected)
            self.assertNotIn(b'Reviewed evidence', body)

    def test_detailed_notes_generate_from_checked_archives_and_save_only_on_request(self):
        second = self.root / 'tools/second.md'
        common.write(second, self.card.read_text(encoding='utf-8').replace('card_id: example', 'card_id: second'))
        self.prepare()
        base = self.start_server()

        def post(path, payload):
            code, _, body = self.request(base, '/api/v1/notes' + path, json.dumps(payload).encode(),
                                         {'Content-Type': 'application/json'})
            return code, json.loads(body)

        selection = {'card_ids': ['example', 'second'], 'focus': '保留版本和配置'}
        with patch.object(notes.shutil, 'which', return_value='codex'), patch.object(
                notes.subprocess, 'run', return_value=CompletedProcess([], 0, '# Detailed note\n\nDraft', '')) as model:
            self.assertEqual(post('/generate', selection)[0], 409)
            model.assert_not_called()
            for index, card_id in enumerate(selection['card_ids']):
                state_store.record(self.root, 'card', card_id, 'reading', True, f'{index + 1:032x}')
            code, draft = post('/generate', selection)
            self.assertEqual(code, 200)
            self.assertIn('Original evidence', model.call_args.kwargs['input'])
            self.assertIn('保留版本和配置', model.call_args.kwargs['input'])
            self.assertNotIn('<script>', model.call_args.kwargs['input'])
        self.assertEqual(list(notes.stored_notes(self.root)), [])

        payload = {**draft, 'id': 'c' * 32, 'version': 0}
        code, saved = post('', payload)
        self.assertEqual(code, 200)
        self.assertEqual(post('', payload), (200, saved))
        self.assertEqual(post('', {**payload, 'markdown': 'stale edit'})[0], 409)
        code, updated = post('', {**payload, 'version': 1, 'markdown': '# Revised\n\nNew detail'})
        self.assertEqual(code, 200)
        self.assertEqual(updated['version'], 2)
        self.assertEqual(json.loads(self.request(base, '/api/v1/notes')[2])['notes'], [updated])

        sha = draft['sources'][0]['sha256']
        state_store.record(self.root, 'card', 'example', 'lifecycle', {
            'state': 'trashed', 'path': 'tools/example.md', 'sha256': sha, 'delete_id': 'd' * 32,
        }, 'a' * 32)
        self.assertEqual(json.loads(self.request(base, '/api/v1/notes')[2])['notes'], [])
        self.assertEqual(post('', {**payload, 'version': 2})[0], 409)
        self.card.unlink()
        reader.purge_snapshots(self.root, {'tools/example.md'})
        self.assertEqual(list(notes.stored_notes(self.root)), [])

    def test_queued_note_retries_and_remains_a_draft_until_saved(self):
        self.prepare()
        base = self.start_server()
        payload = {'id': 'e' * 32, 'card_ids': ['example'], 'focus': '保留实测范围'}
        headers = {'Content-Type': 'application/json'}
        with patch.object(notes, 'generate') as generate:
            for _ in range(2):
                code, _, body = self.request(base, '/api/v1/notes/queue', json.dumps(payload).encode(), headers)
                self.assertEqual(code, 200)
                queued = json.loads(body)
                self.assertEqual(queued['status'], 'queued')
            generate.assert_not_called()
            generate.side_effect = notes.NoteError('暂时失败', 502)
            self.assertEqual(notes.process_pending(self.root)['pending'][0]['id'], payload['id'])
            self.assertEqual(notes.list_notes(self.root, reader.Snapshot(self.root))[0]['last_error'], '暂时失败')
            generate.side_effect = None
            generate.return_value = {'markdown': '# 技术笔记\n\n已核实的版本与条件。', 'sources': queued['sources']}
            self.assertEqual(notes.process_pending(self.root)['generated'][0]['id'], payload['id'])
            self.assertEqual(notes.process_pending(self.root), {'generated': [], 'pending': []})
        draft = notes.list_notes(self.root, reader.Snapshot(self.root))[0]
        self.assertEqual(draft['status'], 'draft')
        self.assertNotIn('last_error', draft)
        save_payload = {key: draft[key] for key in ('id', 'version', 'markdown', 'sources')}
        code, _, body = self.request(base, '/api/v1/notes', json.dumps(save_payload).encode(), headers)
        self.assertEqual(code, 200)
        self.assertEqual(json.loads(body)['status'], 'saved')

    def test_note_sync_keeps_deletion_after_a_late_offline_edit(self):
        self.prepare()
        snapshot = reader.Snapshot(self.root)
        peer = ReaderTests()
        peer.setUp()
        self.addCleanup(peer.doCleanups)
        peer.prepare()
        sync_dir = 'storage/state/notes'
        note_id = 'f' * 32
        payload = {'id': note_id, 'version': 0, 'markdown': '# Original',
                   'sources': notes.references([snapshot.card('example')])}
        saved = notes.save(self.root, snapshot, payload)
        shutil.copytree(self.root / sync_dir, peer.root / sync_dir, dirs_exist_ok=True)
        self.assertEqual(notes.get_note(peer.root, note_id), saved)
        changed = notes.save(peer.root, reader.Snapshot(peer.root), {
            **payload, 'markdown': '# Offline edit', 'version': 1, 'base_revision': saved['revision']})

        base = self.start_server()
        for _ in range(2):
            self.assertEqual(self.request(base, '/api/v1/notes/delete', json.dumps({'id': note_id}).encode(),
                                          {'Content-Type': 'application/json'})[0], 200)
        shutil.copytree(peer.root / sync_dir, self.root / sync_dir, dirs_exist_ok=True)
        shutil.copytree(self.root / sync_dir, peer.root / sync_dir, dirs_exist_ok=True)
        self.assertIsNone(notes.get_note(self.root, note_id))
        self.assertIsNone(notes.get_note(peer.root, note_id))
        with self.assertRaisesRegex(notes.NoteError, '笔记已删除'):
            notes.save(peer.root, reader.Snapshot(peer.root), {**payload, 'version': changed['version']})

    def test_legacy_note_migration_is_idempotent(self):
        note_id = 'a' * 32
        old = {'id': note_id, 'title': 'Legacy', 'status': 'saved', 'version': 1, 'markdown': '# Legacy',
               'sources': [], 'updated_at': common.now()}
        common.json_write(self.root / 'storage/notes' / (note_id + '.json'), old)
        self.assertEqual(notes.migrate(self.root), 1)
        self.assertEqual(notes.migrate(self.root), 0)
        self.assertEqual(notes.get_note(self.root, note_id)['markdown'], old['markdown'])
        self.assertEqual(len(list((self.root / 'storage/state/notes' / note_id).glob('*.json'))), 1)


class ExistingArchivePolicyTests(unittest.TestCase):
    def test_history_threshold_is_decimal_and_equal_boundary_is_retained(self):
        self.assertEqual(archive.HISTORY_LIMIT_BYTES, 100_000_000)
        with tempfile.TemporaryDirectory() as root:
            base = Path(root) / 'repository'
            (base / 'mirror.git').mkdir(parents=True)
            for size in (99_999_999, 100_000_000):
                with patch.object(archive, 'directory_size', return_value=size), patch.object(archive, 'git') as git:
                    self.assertEqual(archive.compact_mirror(root, base, 'a' * 40)['status'], 'below_threshold')
                    git.assert_not_called()

    def test_above_history_threshold_cannot_discard_incomplete_archive(self):
        with tempfile.TemporaryDirectory() as root:
            base = Path(root) / 'repository'
            (base / 'mirror.git').mkdir(parents=True)
            common.json_write(base / 'versions' / ('a' * 40) / 'manifest.json', {
                'kind': 'github', 'commit': 'a' * 40, 'complete': False})
            with patch.object(archive, 'directory_size', return_value=100_000_001), \
                    patch.object(archive, 'git', return_value=b'1\n'):
                with self.assertRaisesRegex(ValueError, '拒绝移除历史'):
                    archive.compact_mirror(root, base, 'a' * 40)
            self.assertTrue((base / 'mirror.git').is_dir())


if __name__ == '__main__':
    unittest.main()
