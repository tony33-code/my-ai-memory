"""Timestamp convergence and real temporary delete/restore/purge transactions."""
from contextlib import ExitStack, contextmanager
import json
import shutil
from pathlib import Path
import sys
import tempfile
import unittest
import uuid
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aimemory import state_store as ss, state_manager as sm, reading_state, common, graph, reader, deletion_cleanup
import viewer_server as viewer
import test_reader as fixtures
import configure_state_sync


class UnifiedStateTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.a, self.b = Path(temporary.name) / 'a', Path(temporary.name) / 'b'

    def record(self, root, field, value, clock=None):
        with patch.object(ss, 'timestamp', return_value=clock or '2026-10-29T08:00:00.000000Z'):
            return ss.record(root, 'card', 'example', field, value, uuid.uuid4().hex)

    def row(self, root, field='reading'):
        return ss.projection(ss.load(root), 'card', 'example', field)

    def life(self, value):
        return {'state': value, 'path': 'tools/example.md', 'sha256': 'a' * 64, 'delete_id': 'b' * 32}

    def test_latest_timestamp_wins_regardless_of_delivery_order(self):
        self.record(self.a, 'reading', True, '2026-10-29T09:00:00.000000Z')
        self.record(self.b, 'reading', False, '2026-10-29T10:00:00.000000Z')
        a, b = ss.export_events(self.a), ss.export_events(self.b)
        ss.import_events(self.a, b); ss.import_events(self.b, a)
        self.assertEqual(self.row(self.a), self.row(self.b))
        self.assertFalse(self.row(self.a)['value'])
        ss.import_events(self.b, a)
        self.assertFalse(self.row(self.b)['value'])

    def test_same_timestamp_has_deterministic_result(self):
        self.record(self.a, 'reading', True)
        self.record(self.b, 'reading', False)
        a, b = ss.export_events(self.a), ss.export_events(self.b)
        ss.import_events(self.a, b); ss.import_events(self.b, a)
        self.assertEqual(self.row(self.a), self.row(self.b))
        self.assertIsInstance(self.row(self.a)['value'], bool)

    def test_clock_rollback_and_observed_remote_clock_are_monotonic(self):
        self.record(self.a, 'reading', True, '2026-10-29T10:00:00.000000Z')
        self.record(self.a, 'reading', False, '2026-10-29T09:00:00.000000Z')
        self.assertGreater(self.row(self.a)['operation_at'], '2026-10-29T10:00:00.000000Z')
        ss.import_events(self.b, ss.export_events(self.a))
        self.record(self.b, 'reading', True, '2026-10-29T08:00:00.000000Z')
        self.assertTrue(self.row(self.b)['value'])
        self.assertGreater(self.row(self.b)['operation_at'], self.row(self.a)['operation_at'])

    def test_retry_uses_original_timestamp_even_with_newer_value_present(self):
        request = uuid.uuid4().hex
        first = ss.record(self.a, 'card', 'example', 'reading', True, request)
        ss.record(self.a, 'card', 'example', 'reading', False, uuid.uuid4().hex)
        self.assertEqual(ss.record(self.a, 'card', 'example', 'reading', True, request), first)
        self.assertFalse(self.row(self.a)['value'])
        with self.assertRaises(ss.StateConflict):
            ss.record(self.a, 'card', 'example', 'reading', False, request)

    def test_same_request_concurrent_retries_publish_one_event(self):
        request = uuid.uuid4().hex
        with ThreadPoolExecutor(max_workers=2) as executor:
            keys = list(executor.map(lambda _: ss.record(self.a, 'card', 'example', 'reading', True, request), range(2)))
        self.assertEqual(keys[0], keys[1])
        self.assertEqual(len(ss.load(self.a)), 1)

    def test_dimensions_do_not_resurrect_deleted_cards(self):
        self.record(self.a, 'lifecycle', self.life('trashed'))
        self.record(self.a, 'reading', True, '2026-10-29T12:00:00.000000Z')
        self.assertEqual(self.row(self.a, 'lifecycle')['value']['state'], 'trashed')
        self.assertTrue(self.row(self.a)['value'])
        with self.assertRaises(ValueError):
            sm.assert_readable(self.a, 'example')

    def test_legacy_baselines_are_preserved_but_never_override_new_unread(self):
        legacy = {'schema_version': 1, 'request_id': uuid.uuid4().hex, 'card_id': 'example', 'is_read': True, 'parents': []}
        common.json_write(self.a / 'storage/reading-state/events' / (ss.digest(legacy) + '.json'), legacy)
        original = (self.a / 'storage/reading-state/events' / (ss.digest(legacy) + '.json')).read_bytes()
        sm.initialize(self.a)
        self.assertTrue(self.row(self.a)['value'])
        self.assertIsNone(self.row(self.a)['operation_at'])
        self.record(self.a, 'reading', False)
        ss.import_events(self.a, {'schema_version': 1, 'events': {ss.digest(legacy): legacy}})
        self.assertFalse(self.row(self.a)['value'])
        self.assertEqual((self.a / 'storage/reading-state/events' / (ss.digest(legacy) + '.json')).read_bytes(), original)

    def test_purge_is_terminal_and_restore_transaction_refuses_it(self):
        self.record(self.a, 'lifecycle', self.life('purged'))
        self.record(self.a, 'lifecycle', self.life('active'), '2026-10-29T15:00:00.000000Z')
        self.assertEqual(self.row(self.a, 'lifecycle')['value']['state'], 'purged')
        with self.assertRaises(ValueError):
            sm.transaction_event(self.a, {'id': uuid.uuid4().hex},
                                 {'card_id': 'example', 'source_path': 'tools/example.md', 'sha256': 'a' * 64, 'id': 'b' * 32}, 'active')

    def test_pending_old_transaction_is_not_promoted_by_late_completion(self):
        old = {'id': uuid.uuid4().hex, 'created_at': '2026-10-29T07:00:00+00:00'}
        self.record(self.a, 'lifecycle', self.life('active'), '2026-10-29T08:00:00.000000Z')
        event = sm.transaction_event(self.a, old,
                                     {'card_id': 'example', 'source_path': 'tools/example.md', 'sha256': 'a' * 64, 'id': 'b' * 32}, 'trashed')
        with self.assertRaises(ValueError):
            sm.validate_effect(self.a, event)

    def test_device_identity_and_receipts_survive_initialization_and_exchange(self):
        sm.initialize(self.a)
        first = sm.overview(self.a)['local']['device_id']
        sm.initialize(self.a)
        self.assertEqual(sm.overview(self.a)['local']['device_id'], first)
        key = self.record(self.a, 'reading', True)
        ss.acknowledge(self.a, key)
        ss.import_events(self.b, ss.export_events(self.a, include_receipts=True))
        self.assertIn(key, ss.receipts(self.b)[first])
        before = ss.export_events(self.b, include_receipts=True)
        tampered = ss.export_events(self.a, include_receipts=True)
        tampered['receipts'][first][key] = '2026-10-29T01:00:00.000000Z'
        with self.assertRaises(ValueError):
            ss.import_events(self.b, tampered)
        self.assertEqual(ss.export_events(self.b, include_receipts=True), before)

    def test_sync_configuration_preserves_existing_folders_and_never_starts_services(self):
        config = self.a / 'config.xml'
        config.parent.mkdir(parents=True)
        original = b'<configuration><gui><address>127.0.0.1:0</address><apikey>private-test</apikey></gui><folder id="my-ai-memory-web" path="old/web" type="sendreceive"><device id="peer"/><paused>true</paused></folder><folder id="my-ai-memory-posts" path="old/posts" type="sendreceive"><paused>true</paused></folder></configuration>'
        config.write_bytes(original)
        with patch.object(configure_state_sync.subprocess, 'run', return_value=type('Result', (), {'stdout': b'', 'returncode': 0})()):
            preview = configure_state_sync.configure(self.a, config)
            self.assertEqual(config.read_bytes(), original)
            self.assertEqual(preview['status'], 'preview')
            applied = configure_state_sync.configure(self.a, config, True)
            self.assertFalse(applied['syncthing_started'])
            self.assertNotIn('private-test', json.dumps(applied))
            xml = configure_state_sync.ET.fromstring(config.read_bytes())
            self.assertEqual(xml.find("folder[@id='my-ai-memory-web']").findtext('paused'), 'true')
            self.assertEqual(xml.find("folder[@id='my-ai-memory-posts']").get('path'), 'old/posts')
            self.assertEqual(xml.find("folder[@id='my-ai-memory-state']").findtext('paused'), 'false')
            self.assertEqual(configure_state_sync.configure(self.a, config, True)['status'], 'already_configured')

    def test_legacy_successful_lifecycle_uses_recorded_time_and_is_idempotent(self):
        common.json_write(self.a / 'storage/trash/old/deletion.json', {
            'id': 'b' * 32, 'card_id': 'example', 'source_path': 'tools/example.md',
            'sha256': 'a' * 64, 'status': 'restored', 'restored_at': '2026-10-20T07:00:00+00:00'})
        sm.initialize(self.a)
        first = self.row(self.a, 'lifecycle')
        self.assertEqual(first['value']['state'], 'active')
        self.assertEqual(first['operation_at'], '2026-10-20T07:00:00.000000Z')
        sm.initialize(self.a)
        self.assertEqual(self.row(self.a, 'lifecycle'), first)

    def test_unidentifiable_old_purge_is_reported_without_guessing(self):
        path = self.a / 'storage/deletion-log.jsonl'
        common.write(path, json.dumps({'id': 'b' * 32, 'status': 'permanently_purged',
                                      'source_path': 'tools/unknown.md', 'title': 'Unknown',
                                      'purged_at': '2026-10-20T07:00:00+00:00'}) + '\n')
        common.json_write(self.a / 'storage/delete-jobs' / ('b' * 32 + '.json'), {
            'id': 'b' * 32, 'operation': 'delete', 'status': 'completed',
            'path': 'tools/unknown.md', 'title': 'Unknown'})
        common.json_write(self.a / 'storage/delete-jobs' / ('c' * 32 + '.json'), {
            'id': 'c' * 32, 'operation': 'purge', 'status': 'completed',
            'purged': [{'id': 'b' * 32, 'source_path': 'tools/unknown.md', 'title': 'Unknown',
                        'purged_at': '2026-10-20T07:00:00+00:00'}]})
        sm.initialize(self.a)
        self.assertFalse(ss.lifecycle(self.a))
        self.assertEqual(len(sm.overview(self.a)['legacy_migration']['unresolved']), 1)

    def test_later_legacy_purge_links_recorded_identity_and_cannot_be_resurrected(self):
        common.json_write(self.a / 'storage/trash/old/deletion.json', {
            'id': 'b' * 32, 'card_id': 'example', 'source_path': 'tools/example.md', 'title': 'Example',
            'sha256': 'a' * 64, 'status': 'restored', 'restored_at': '2026-10-20T07:00:00+00:00'})
        common.write(self.a / 'storage/deletion-log.jsonl', json.dumps({
            'id': 'c' * 32, 'status': 'permanently_purged', 'source_path': 'tools/example.md',
            'title': 'Example', 'purged_at': '2026-10-21T07:00:00+00:00'}) + '\n')
        sm.initialize(self.a)
        self.assertEqual(ss.lifecycle(self.a)['example']['value']['state'], 'purged')
        self.assertFalse(sm.overview(self.a)['legacy_migration']['unresolved'])


class LifecycleTransactionTests(unittest.TestCase):
    def setUp(self):
        self.fixture = fixtures.ReaderTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.root, self.card = self.fixture.root, self.fixture.card
        self.jobs = {}
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        for name, value in {'ROOT': self.root, 'TRASH': self.root / 'storage/trash',
                            'JOBS': self.root / 'storage/delete-jobs', 'AUDIT_LOG': self.root / 'storage/audit.jsonl',
                            'LOCK_PATH': self.root / 'storage/.memory.lock'}.items():
            self.stack.enter_context(patch.object(viewer, name, value))
        self.stack.enter_context(patch.object(viewer, 'sync', return_value={'revision': 'f' * 64}))
        self.stack.enter_context(patch.object(viewer, 'wait_for_index', side_effect=lambda root, revision, expected: self.index()))
        self.stack.enter_context(patch.object(viewer, 'index_status', side_effect=self.index))
        self.stack.enter_context(patch.object(viewer, 'reconcile_restored_index'))

    def index(self, *args, **kwargs):
        return {'active': {'status': 'processed', 'documents': [
            {'path': c['path'], 'sha256': c['sha256']} for c in graph.cards(self.root)]}, 'job': {'status': 'processed'}}

    def run_operation(self, operation, path=None, job=None):
        job = job or {'id': uuid.uuid4().hex, 'operation': operation, 'created_at': common.now()}
        self.jobs[job['id']] = job
        viewer.persist_job(job)
        lock = viewer.LOCK_PATH.open('x')
        if operation == 'delete':
            viewer.run_delete(self.jobs, job['id'], {'path': 'tools/example.md', 'sha256': common.digest(self.card.read_bytes())}, lock)
        elif operation == 'restore':
            viewer.run_restore(self.jobs, job['id'], path, lock)
        else:
            viewer.run_purge(self.jobs, job['id'], [path], lock)
        self.assertFalse(viewer.LOCK_PATH.exists())
        return self.jobs[job['id']]

    def manifest(self):
        return next(path for path in (self.root / 'storage/trash').glob('*/deletion.json')
                    if json.loads(path.read_text(encoding='utf-8'))['status'] == 'completed')

    @contextmanager
    def peer(self, fixture):
        previous = self.root, self.card, self.jobs
        self.root, self.card, self.jobs = fixture.root, fixture.card, {}
        try:
            with ExitStack() as stack:
                for name, value in {'ROOT': self.root, 'TRASH': self.root / 'storage/trash',
                                    'JOBS': self.root / 'storage/delete-jobs', 'AUDIT_LOG': self.root / 'storage/audit.jsonl',
                                    'LOCK_PATH': self.root / 'storage/.memory.lock'}.items():
                    stack.enter_context(patch.object(viewer, name, value))
                yield
        finally:
            self.root, self.card, self.jobs = previous

    def apply_peer_action(self):
        with patch.object(viewer, 'enqueue_task') as enqueue:
            viewer.synchronize_states(self.jobs)
        self.assertTrue(enqueue.called)
        task = enqueue.call_args.args[0]
        job = self.jobs[task['job_id']]
        path = task.get('restore_path')
        if job['operation'] == 'purge':
            path = task['manifest_paths'][0]
        result = self.run_operation(job['operation'], path, job)
        self.assertEqual(result['status'], 'completed', result)
        return job

    def test_real_delete_restore_preserve_bytes_reading_and_commit_only_after_index(self):
        original = self.card.read_bytes()
        ss.record(self.root, 'card', 'example', 'reading', True, uuid.uuid4().hex)
        self.fixture.prepare()
        deleted = self.run_operation('delete')
        self.assertEqual(deleted['status'], 'completed', deleted)
        self.assertFalse(self.card.exists())
        lifecycle = ss.lifecycle(self.root)['example']
        self.assertEqual(lifecycle['value']['state'], 'trashed')
        self.assertEqual(len(graph.cards(self.root)), 0)
        restored = self.run_operation('restore', self.manifest())
        self.assertEqual(restored['status'], 'completed', restored)
        self.assertEqual(self.card.read_bytes(), original)
        self.assertEqual(len(graph.cards(self.root)), 1)
        self.assertEqual(ss.lifecycle(self.root)['example']['value']['state'], 'active')
        self.assertTrue(reading_state.get_states(self.root, ['example'])['states'][0]['is_read'])

    def test_failed_delete_rolls_back_without_publishing_lifecycle(self):
        original = self.card.read_bytes()
        with patch.object(viewer, 'wait_for_index', side_effect=RuntimeError('index failed')):
            result = self.run_operation('delete')
        self.assertEqual(result['status'], 'failed')
        self.assertEqual(self.card.read_bytes(), original)
        sm.recover_outbox(self.root)
        self.assertNotIn('example', ss.lifecycle(self.root))

    def test_completed_delete_with_publish_failure_is_recovered_from_manifest(self):
        with patch.object(sm, 'commit_transaction', side_effect=OSError('state disk temporarily unavailable')):
            result = self.run_operation('delete')
        self.assertEqual(result['status'], 'completed')
        self.assertNotIn('example', ss.lifecycle(self.root))
        sm.recover_outbox(self.root)
        self.assertEqual(ss.lifecycle(self.root)['example']['value']['state'], 'trashed')

    def test_real_purge_removes_snapshot_and_preserves_terminal_event(self):
        self.fixture.prepare()
        snapshot = reader.Snapshot(self.root).folder
        self.assertEqual(self.run_operation('delete')['status'], 'completed')
        manifest = self.manifest()
        delete_id = json.loads(manifest.read_text(encoding='utf-8'))['id']
        result = self.run_operation('purge', manifest)
        self.assertEqual(result['status'], 'completed', result)
        self.assertFalse(snapshot.exists())
        self.assertFalse(manifest.exists())
        self.assertEqual(ss.lifecycle(self.root)['example']['value']['state'], 'purged')
        self.assertFalse(list((self.root / 'storage/runtime/state-purge-outbox').glob('*.json')))
        self.assertEqual(result['purged'][0]['id'], delete_id)
        self.assertNotIn('queue_request', result)
        event_id = ss.lifecycle(self.root)['example']['event_id']
        self.assertIn(event_id, ss.load(self.root))
        self.assertIn(event_id, ss.receipts(self.root)[ss.device(self.root)['device_id']])
        self.assertTrue(any(json.loads(path.read_text(encoding='utf-8')).get('status') == 'completed'
                            for path in (self.root / 'storage/delete-jobs').glob(f'{delete_id}.json')))
        audit = self.root / 'storage/audit.jsonl'
        rows = [json.loads(line) for line in audit.read_text(encoding='utf-8').splitlines()]
        self.assertTrue(any(row.get('id') == delete_id and row.get('status') == 'permanently_purged'
                            for row in rows))

    def test_inactive_index_snapshot_with_related_path_reference_is_selected(self):
        index_root = self.root / 'storage/lightrag/codex_index'
        active = index_root / ('a' * 64 + '-active')
        stale = index_root / ('b' * 64 + '-stale')
        active.mkdir(parents=True)
        stale.mkdir(parents=True)
        common.json_write(stale / 'manifest.json', {'documents': [{'path': 'tools/other.md'}]})
        common.write(stale / 'corpus.json', '{"text":"Related: tools/example.md"}')
        status = {'active': {'generation': active.name, 'documents': []},
                  'job': {'status': 'processed'}}
        with patch.object(viewer, 'index_status', return_value=status):
            matches = viewer.inactive_snapshots_with_cards({'tools/example.md'})
        self.assertEqual(matches, [stale])

    def test_peer_delete_runs_local_transaction_without_creating_a_new_business_event(self):
        incoming = sm.transaction_event(self.root, {'id': uuid.uuid4().hex}, {
            'id': 'b' * 32, 'card_id': 'example', 'source_path': 'tools/example.md',
            'sha256': common.digest(self.card.read_bytes())}, 'trashed')
        key = ss.publish(self.root, incoming)
        self.assertEqual(graph.cards(self.root), [])
        plans = sm.plan_lifecycle(self.root)
        self.assertEqual(plans[0]['operation'], 'delete')
        job = {'id': uuid.uuid4().hex, 'operation': 'delete', 'sync_event_id': key, 'sync_target': 'trashed'}
        result = self.run_operation('delete', job=job)
        self.assertEqual(result['status'], 'completed', result)
        self.assertEqual(len(ss.load(self.root)), 1)
        self.assertEqual(sm.plan_lifecycle(self.root), [])
        self.assertTrue(any(key in events for events in ss.receipts(self.root).values()))

    def test_remote_delete_immediately_blocks_existing_snapshot_before_file_application(self):
        self.fixture.prepare()
        event = sm.transaction_event(self.root, {'id': uuid.uuid4().hex}, {
            'id': 'b' * 32, 'card_id': 'example', 'source_path': 'tools/example.md',
            'sha256': common.digest(self.card.read_bytes())}, 'trashed')
        ss.publish(self.root, event)
        self.assertTrue(self.card.exists())
        with self.assertRaises(reader.SnapshotUnavailable):
            reader.Snapshot(self.root)

    def test_peer_delete_targets_current_local_card_even_when_sha_changed(self):
        original = self.card.read_bytes()
        event = sm.transaction_event(self.root, {'id': uuid.uuid4().hex}, {
            'id': 'b' * 32, 'card_id': 'example', 'source_path': 'tools/example.md', 'sha256': 'a' * 64}, 'trashed')
        ss.publish(self.root, event)
        plan = sm.plan_lifecycle(self.root)[0]
        self.assertEqual(plan['status'], 'action')
        self.assertEqual(plan['operation'], 'delete')
        self.assertEqual(plan['payload']['path'], 'tools/example.md')
        self.assertEqual(plan['payload']['sha256'], common.digest(original))
        with patch.object(viewer, 'enqueue_task') as enqueue:
            viewer.synchronize_states(self.jobs)
        enqueue.assert_called_once()
        self.assertEqual(self.card.read_bytes(), original)

    def test_offline_repeat_delete_and_purge_reuse_existing_trash_by_card_id(self):
        self.assertEqual(self.run_operation('delete')['status'], 'completed')
        manifest = json.loads(self.manifest().read_text(encoding='utf-8'))
        delete_id = manifest['id']
        peer = fixtures.ReaderTests()
        peer.setUp()
        self.addCleanup(peer.doCleanups)
        value = {**manifest['state_event']['value'], 'delete_id': uuid.uuid4().hex}
        with patch.object(ss, 'timestamp', return_value='2099-01-01T00:00:00.000000Z'):
            repeated = ss.record(peer.root, 'card', 'example', 'lifecycle', value, uuid.uuid4().hex)
        ss.import_events(self.root, ss.export_events(peer.root))
        plan = sm.plan_lifecycle(self.root)[0]
        self.assertEqual((plan['status'], plan['event_id']), ('verify_trashed', repeated))

        purge = {**value, 'state': 'purged'}
        with patch.object(ss, 'timestamp', return_value='2099-01-01T00:00:00.000000Z'):
            ss.record(peer.root, 'card', 'example', 'lifecycle', purge, uuid.uuid4().hex)
        ss.import_events(self.root, ss.export_events(peer.root))
        plan = sm.plan_lifecycle(self.root)[0]
        self.assertEqual((plan['status'], plan['operation']), ('action', 'purge'))
        self.assertEqual(plan['payload']['id'], delete_id)

    def test_reference_cleanup_uses_exact_paths_and_restores_last_line_without_newline(self):
        meta, _ = common.document(self.card)
        meta['card_id'] = 'reference'
        reference = self.root / 'tools/reference.md'
        body = '# Reference\n\n## Notes\nSee docs/tools/example.md.\n\n## Related Projects\n- tools/example.md'
        common.write(reference, common.markdown(meta, body).rstrip('\n'))
        before = reference.read_bytes()
        changes = deletion_cleanup.prune_card_references(self.root, 'tools/example.md')
        after = reference.read_text(encoding='utf-8')
        self.assertIn('docs/tools/example.md.', after)
        self.assertNotIn('- tools/example.md', after)
        deletion_cleanup.restore_card_references(self.root, changes)
        self.assertEqual(reference.read_bytes(), before)

    def test_reference_cleanup_rejects_exact_reference_outside_related_list(self):
        meta, _ = common.document(self.card)
        meta['card_id'] = 'reference'
        reference = self.root / 'tools/reference.md'
        body = '# Reference\n\n## Notes\nSee tools/example.md for details.'
        common.write(reference, common.markdown(meta, body))
        before = reference.read_bytes()
        with self.assertRaisesRegex(ValueError, 'tools/reference.md:'):
            deletion_cleanup.prune_card_references(self.root, 'tools/example.md')
        self.assertEqual(reference.read_bytes(), before)

    def test_pending_peer_deleted_cards_still_protect_shared_sources(self):
        second = self.root / 'tools/second.md'
        common.write(second, self.card.read_text(encoding='utf-8').replace('card_id: example', 'card_id: second'))
        events = {}
        for card_id, path in [('example', self.card), ('second', second)]:
            event = sm.transaction_event(self.root, {'id': uuid.uuid4().hex}, {
                'id': uuid.uuid4().hex, 'card_id': card_id, 'source_path': common.relative(self.root, path),
                'sha256': common.digest(path.read_bytes())}, 'trashed')
            events[card_id] = event
            ss.publish(self.root, event)
        self.assertEqual(graph.cards(self.root), [])
        result = self.run_operation('delete', job={'id': uuid.uuid4().hex, 'operation': 'delete',
            'sync_event_id': ss.digest(events['example']), 'sync_target': 'trashed'})
        self.assertEqual(result['status'], 'completed', result)
        self.assertTrue(second.exists())
        self.assertTrue((self.fixture.source / 'content.md').exists())
        self.assertTrue((self.fixture.source / 'manifest.json').exists())

    def test_consumer_status_does_not_expose_inbox_or_jobs(self):
        common.write(self.root / 'inbox/private.md', common.markdown({'type': 'web', 'status': 'inbox'}, '# Private'))
        result = sm.overview(self.root, consumer=True)
        self.assertNotIn('local', result)
        self.assertNotIn('inbox', json.dumps(result))

    def test_inventory_records_verified_local_index_without_calling_services(self):
        revision = 'e' * 64
        generation = revision + '-1234abcd'
        common.json_write(self.root / 'storage/lightrag/codex_index/active.json', {'generation': generation})
        common.json_write(self.root / 'storage/lightrag/codex_index' / generation / 'manifest.json', {
            'status': 'processed', 'revision': revision,
            'documents': [{'path': 'tools/example.md', 'sha256': common.digest(self.card.read_bytes())}]})
        with patch.object(graph, 'api', side_effect=AssertionError('Metadata publication must not call services')):
            status = sm.publish_inventory(self.root)
        fields = {row['field'] for row in status['business']}
        self.assertTrue({'content_revision', 'index_policy', 'selected_revision', 'published_release'} <= fields)
        self.assertEqual(status['local']['index']['active']['revision'], revision)
        self.assertFalse(status['local']['index']['live_service_checked'])

    def test_two_directories_converge_delete_restore_and_purge_without_echo(self):
        peer = fixtures.ReaderTests()
        peer.setUp()
        self.addCleanup(peer.doCleanups)
        original = peer.card.read_bytes()
        self.assertEqual(self.run_operation('delete')['status'], 'completed')
        package = ss.export_events(self.root, include_receipts=True)
        with self.peer(peer):
            ss.import_events(self.root, package)
            self.apply_peer_action()
            self.assertFalse(self.card.exists())
            self.assertEqual(len(ss.load(self.root)), len(package['events']))
            peer_package = ss.export_events(self.root, include_receipts=True)
        ss.import_events(self.root, peer_package)
        self.assertEqual(self.run_operation('restore', self.manifest())['status'], 'completed')
        package = ss.export_events(self.root, include_receipts=True)
        with self.peer(peer):
            ss.import_events(self.root, package)
            self.apply_peer_action()
            self.assertEqual(self.card.read_bytes(), original)
        self.assertEqual(self.run_operation('delete')['status'], 'completed')
        self.assertEqual(self.run_operation('purge', self.manifest())['status'], 'completed')
        package = ss.export_events(self.root, include_receipts=True)
        with self.peer(peer):
            ss.import_events(self.root, package)
            self.apply_peer_action()  # Delete local bytes first, without acknowledging purge early.
            self.assertTrue(sm.plan_lifecycle(self.root))
            self.apply_peer_action()
            self.assertFalse(self.card.exists())
            self.assertEqual(sm.plan_lifecycle(self.root), [])
            self.assertEqual(len(ss.load(self.root)), len(package['events']))

    def test_partial_purge_after_manifest_removed_can_retry_from_durable_outbox(self):
        self.assertEqual(self.run_operation('delete')['status'], 'completed')
        manifest = self.manifest()
        delete_id = json.loads(manifest.read_text(encoding='utf-8'))['id']
        original_rmtree = shutil.rmtree
        interrupted = False
        def fail_once(path, *args, **kwargs):
            nonlocal interrupted
            if Path(path).parent == viewer.TRASH and not interrupted:
                interrupted = True
                manifest.unlink()
                raise PermissionError('simulated Windows sharing violation')
            return original_rmtree(path, *args, **kwargs)
        with patch.object(viewer.shutil, 'rmtree', side_effect=fail_once):
            result = self.run_operation('purge', manifest)
        self.assertEqual(result['status'], 'failed')
        self.assertEqual(ss.lifecycle(self.root)['example']['value']['state'], 'trashed')
        self.assertTrue((self.root / 'storage/delete-jobs' / f'{delete_id}.json').exists())
        viewer.retry_purge_outboxes()
        self.assertEqual(ss.lifecycle(self.root)['example']['value']['state'], 'purged')
        self.assertFalse(manifest.parent.exists())
        self.assertTrue((self.root / 'storage/delete-jobs' / f'{delete_id}.json').exists())
        audit = self.root / 'storage/audit.jsonl'
        rows = [json.loads(line) for line in audit.read_text(encoding='utf-8').splitlines()]
        self.assertTrue(any(row.get('id') == delete_id and row.get('status') == 'permanently_purged'
                            for row in rows))


if __name__ == '__main__':
    unittest.main()
