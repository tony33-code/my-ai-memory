"""Compatibility API backed by the unified timestamp-ordered state store."""
from . import state_store
from .state_store import StateConflict, encoded, digest, valid_id, locked, validate, load


def state(events, card_id):
    row = state_store.projection(events, 'card', card_id, 'reading')
    return {'card_id': card_id, 'is_read': row['value'] if row['has_history'] else False,
            'version': row['version'], 'has_history': row['has_history'], 'conflict': False,
            'sync_pending': row['sync_pending'], 'heads': [row['event_id']] if row['event_id'] else [],
            'updated_at': row['operation_at']}


def get_states(root, card_ids):
    with locked(root):
        events = load(root)
        return {'schema_version': 2, 'states': [state(events, card_id) for card_id in sorted(set(card_ids))]}


def set_state(root, card_id, is_read, expected_version, request_id):
    import re
    if not isinstance(expected_version, str) or not re.fullmatch('[a-f0-9]{64}', expected_version):
        raise ValueError('Invalid context version')
    state_store.record(root, 'card', card_id, 'reading', is_read, request_id, expected_version)
    return get_states(root, [card_id])['states'][0]


def export_events(root):
    bundle = state_store.export_events(root)
    bundle['events'] = {key: event for key, event in bundle['events'].items() if state_store.parts(event)[2] == 'reading'}
    return bundle


def import_events(root, bundle):
    if not isinstance(bundle, dict) or not isinstance(bundle.get('events'), dict):
        raise ValueError('Invalid reading-state bundle')
    state_store.check_set(bundle['events'])
    if any(state_store.parts(event)[2] != 'reading' for event in bundle['events'].values()):
        raise ValueError('Use the unified state import for non-reading events')
    return state_store.import_events(root, bundle)


import json


def http_request(handler, root, card_ids, send):
    """Shared HTTP contract for producer viewer and independent reader."""
    try:
        if handler.command == 'GET':
            send(200, get_states(root, card_ids))
            return
        if handler.headers.get_content_type() != 'application/json':
            send(415, {'error': 'JSON required'})
            return
        length = int(handler.headers.get('Content-Length', '0'))
        if not 0 < length <= 8192:
            raise ValueError('Invalid request size')
        payload = json.loads(handler.rfile.read(length))
        if not isinstance(payload, dict) or set(payload) != {'card_id', 'is_read', 'expected_version', 'request_id'}:
            raise ValueError('Invalid reading-state request fields')
        if payload['card_id'] not in card_ids:
            send(404, {'error': 'Card is not available'})
            return
        send(200, set_state(root, **payload))
    except StateConflict as error:
        send(409, {'error': str(error)})
    except (ValueError, TypeError, UnicodeError) as error:
        send(400, {'error': str(error)})
    except (OSError, TimeoutError):
        send(503, {'error': 'Reading state unavailable; retry'})
