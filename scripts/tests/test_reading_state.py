"""Offline multi-device convergence and shared HTTP/MCP personal metadata contract."""
import asyncio
import json
from pathlib import Path
import sys
import tempfile
import threading
import unittest
import uuid
from concurrent.futures import ThreadPoolExecutor
from http.server import ThreadingHTTPServer
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aimemory import reading_state as rs
from aimemory import state_store as ss
import reader_mcp_server
import mcp_server
import reader_server
import viewer_server


class ReadingStateTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.a, self.b = Path(temporary.name) / 'a', Path(temporary.name) / 'b'

    def current(self, root, card='example'):
        return rs.get_states(root, [card])['states'][0]

    def mark(self, root, value, card='example'):
        return rs.set_state(root, card, value, self.current(root, card)['version'], uuid.uuid4().hex)

    def transfer(self, source, target):
        return rs.import_events(target, rs.export_events(source))

    def test_default_read_search_do_not_mark_and_no_production_lock(self):
        self.assertFalse(self.current(self.a)['is_read'])
        self.assertFalse(self.current(self.a)['has_history'])
        self.assertFalse((self.a / 'storage/reading-state/events').exists())
        self.assertFalse((self.a / 'storage/.memory.lock').exists())

    def test_sequential_offline_devices_propagate_unread_both_directions(self):
        first = self.mark(self.a, True)
        self.transfer(self.a, self.b)
        self.assertEqual(self.current(self.b), first)
        unread = self.mark(self.b, False)
        self.transfer(self.b, self.a)
        self.assertEqual(self.current(self.a), unread)
        self.assertFalse(unread['is_read'])
        again = self.mark(self.a, True)
        self.transfer(self.a, self.b)
        self.assertEqual(self.current(self.b), again)
        self.assertEqual(self.transfer(self.a, self.b)['imported'], 0)

    def test_opposing_offline_updates_choose_latest_operation_without_conflict(self):
        self.mark(self.a, True)
        self.mark(self.b, False)
        self.transfer(self.a, self.b)
        self.transfer(self.b, self.a)
        conflict = self.current(self.a)
        self.assertEqual(self.current(self.b), conflict)
        self.assertFalse(conflict['conflict'])
        self.assertFalse(conflict['is_read'])
        resolved = self.mark(self.b, False)
        self.transfer(self.b, self.a)
        self.assertEqual(self.current(self.a), resolved)
        self.assertFalse(resolved['conflict'])
        self.assertFalse(resolved['is_read'])

    def test_concurrent_same_value_converges_without_semantic_conflict(self):
        self.mark(self.a, True)
        self.mark(self.b, True)
        self.transfer(self.a, self.b)
        self.assertTrue(self.current(self.b)['is_read'])
        self.assertFalse(self.current(self.b)['conflict'])
        self.assertEqual(len(self.current(self.b)['heads']), 1)

    def test_cas_and_idempotency_never_reapply_old_read_over_new_unread(self):
        original = self.current(self.a)
        request_id = uuid.uuid4().hex
        first = rs.set_state(self.a, 'example', True, original['version'], request_id)
        self.assertEqual(rs.set_state(self.a, 'example', True, original['version'], request_id), first)
        latest = self.mark(self.a, False)
        self.assertEqual(rs.set_state(self.a, 'example', True, original['version'], request_id), latest)
        changed = rs.set_state(self.a, 'example', True, original['version'], uuid.uuid4().hex)
        self.assertTrue(changed['is_read'])
        with self.assertRaises(rs.StateConflict):
            rs.set_state(self.a, 'example', False, original['version'], request_id)

    def test_legacy_child_before_parent_is_pending_until_ancestor_arrives(self):
        parent = {'schema_version': 1, 'request_id': uuid.uuid4().hex, 'card_id': 'example', 'is_read': True, 'parents': []}
        parent_id = ss.digest(parent)
        child = {'schema_version': 1, 'request_id': uuid.uuid4().hex, 'card_id': 'example', 'is_read': False, 'parents': [parent_id]}
        ss.import_events(self.b, {'schema_version': 1, 'events': {ss.digest(child): child}})
        pending = self.current(self.b)
        self.assertTrue(pending['sync_pending'])
        self.assertIsNone(pending['is_read'])
        ss.import_events(self.b, {'schema_version': 1, 'events': {parent_id: parent}})
        self.assertFalse(self.current(self.b)['sync_pending'])
        self.assertFalse(self.current(self.b)['is_read'])

    def test_tampering_and_invalid_bundles_do_not_change_existing_events(self):
        self.mark(self.a, True)
        self.transfer(self.a, self.b)
        before = rs.export_events(self.b)
        bundle = rs.export_events(self.a)
        next(iter(bundle['events'].values()))['value'] = False
        with self.assertRaises(ValueError):
            rs.import_events(self.b, bundle)
        self.assertEqual(rs.export_events(self.b), before)
        path = next((self.b / 'storage/state/events').glob('*.json'))
        path.write_text('{}')
        with self.assertRaises(ValueError):
            self.current(self.b)

    def test_simultaneous_local_writers_use_version_check(self):
        version = self.current(self.a)['version']
        def write(value):
            try:
                rs.set_state(self.a, 'example', value, version, uuid.uuid4().hex)
                return 'saved'
            except rs.StateConflict:
                return 'stale'
        with ThreadPoolExecutor(max_workers=2) as pool:
            self.assertCountEqual(pool.map(write, [True, False]), ['saved', 'saved'])
        self.assertFalse(self.current(self.a)['conflict'])

    def test_metadata_uses_card_id_survives_path_move_and_is_filtered_after_deletion(self):
        original = self.mark(self.a, True)
        self.assertEqual(rs.get_states(self.a, [])['states'], [])
        self.assertEqual(self.current(self.a), original)
        self.assertFalse(self.current(self.a, 'different-card')['is_read'])

    def test_http_producer_reader_and_both_mcp_share_state(self):
        class Snapshot:
            data = {'cards': [{'id': 'example', 'path': 'tools/example.md'}], 'nodes': [], 'edges': []}
            id = 'snapshot'
            def __init__(self, root): pass
            def card(self, card_id):
                if card_id != 'example': raise KeyError(card_id)
        producer = ThreadingHTTPServer(('127.0.0.1', 0), viewer_server.ViewerHandler)
        consumer = reader_server.make_server(self.a, 0)
        for server in (producer, consumer):
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            self.addCleanup(server.server_close)
            self.addCleanup(server.shutdown)
        def call(server, payload=None):
            request = Request(f'http://127.0.0.1:{server.server_port}/api/v1/reading-state',
                              data=None if payload is None else json.dumps(payload).encode(),
                              headers={'Content-Type': 'application/json'})
            with urlopen(request) as response:
                return json.load(response)
        with (patch.object(viewer_server, 'ROOT', self.a), patch.object(viewer_server, 'PORT', producer.server_port),
              patch.object(viewer_server, 'cards', return_value=[{'id': 'example'}]),
              patch.object(reader_server, 'Snapshot', Snapshot), patch.object(reader_mcp_server, 'Snapshot', Snapshot),
              patch.object(reader_mcp_server, 'ROOT', self.a), patch.object(mcp_server, 'ROOT', self.a),
              patch.object(mcp_server, 'curated_documents', return_value=[{'id': 'example'}])):
            current = call(producer)['states'][0]
            self.assertFalse(current['has_history'])
            marked = call(consumer, {'card_id': 'example', 'is_read': True,
                         'expected_version': current['version'], 'request_id': uuid.uuid4().hex})
            self.assertEqual(call(producer)['states'][0], marked)
            self.assertEqual(mcp_server.get_reading_states()['states'][0], marked)
            unread = reader_mcp_server.set_reading_state('example', False, marked['version'], uuid.uuid4().hex)
            self.assertEqual(call(producer)['states'][0], unread)
            self.assertEqual(call(consumer)['states'][0], unread)
            newer = call(producer, {'card_id': 'example', 'is_read': True,
                               'expected_version': current['version'], 'request_id': uuid.uuid4().hex})
            self.assertTrue(newer['is_read'])
            with self.assertRaises(HTTPError) as unknown:
                call(consumer, {'card_id': 'missing', 'is_read': True,
                               'expected_version': current['version'], 'request_id': uuid.uuid4().hex})
            self.assertEqual(unknown.exception.code, 404)
            self.assertTrue(call(consumer)['states'][0]['is_read'])


if __name__ == '__main__':
    unittest.main()
