"""Compatibility API backed by the unified timestamp-ordered state store."""
from . import state_store
from .state_store import StateConflict, encoded, digest, valid_id, locked, validate, load


def state_from_projection(row):
    return {'card_id': row['object_id'], 'is_read': row['value'] if row['has_history'] else False,
            'version': row['version'], 'has_history': row['has_history'], 'conflict': False,
            'sync_pending': row['sync_pending'], 'heads': [row['event_id']] if row['event_id'] else [],
            'updated_at': row['operation_at']}


def state(events, card_id):
    return state_from_projection(state_store.projection(events, 'card', card_id, 'reading'))


def get_states(root, card_ids, *, check_lifecycle=False):
    with locked(root):
        events = load(root)
    by_card = {}
    lifecycle = {}
    for key, event in events.items():
        object_type, object_id, field, _ = state_store.parts(event)
        if object_type == 'card' and field == 'reading':
            by_card.setdefault(object_id, {})[key] = event
        elif check_lifecycle and object_type == 'card' and field == 'lifecycle':
            lifecycle.setdefault(object_id, {})[key] = event
    result = {'schema_version': 2}
    active_ids = set(card_ids)
    if check_lifecycle:
        rows = [state_store.projection(group, 'card', card_id, 'lifecycle')
                for card_id, group in lifecycle.items()]
        result['lifecycle_event_ids'] = sorted(row['event_id'] for row in rows)
        active_ids.difference_update(row['object_id'] for row in rows if row['value']['state'] != 'active')
    result['states'] = [state(by_card.get(card_id, {}), card_id) for card_id in sorted(active_ids)]
    return result


def set_state(root, card_id, is_read, expected_version, request_id, *, require_active=False):
    import re
    if not isinstance(expected_version, str) or not re.fullmatch('[a-f0-9]{64}', expected_version):
        raise ValueError('Invalid context version')
    row = state_store.record_with_projection(
        root, 'card', card_id, 'reading', is_read, request_id, expected_version,
        require_active=require_active)
    return state_from_projection(row)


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


def http_request(handler, root, card_ids, send, *, check_lifecycle=False):
    """Shared HTTP contract for producer viewer and independent reader."""
    try:
        if handler.command == 'GET':
            send(200, get_states(root, card_ids, check_lifecycle=check_lifecycle))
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
        send(200, set_state(root, **payload, require_active=check_lifecycle))
    except KeyError:
        send(404, {'error': 'Card is not available'})
    except StateConflict as error:
        send(409, {'error': str(error)})
    except (ValueError, TypeError, UnicodeError) as error:
        send(400, {'error': str(error)})
    except (OSError, TimeoutError):
        send(503, {'error': 'Reading state unavailable; retry'})
