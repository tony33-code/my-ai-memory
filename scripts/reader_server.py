"""Loopback-only reader web service for an explicitly prepared snapshot."""
from __future__ import annotations

import argparse
import json
import mimetypes
import re
import uuid
from threading import Lock
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, unquote, urlsplit

from aimemory.reader import Snapshot, SnapshotUnavailable, status
from aimemory.common import json_read, json_write
from aimemory import notes, reading_state, state_manager, state_store


def visible_data(root, snapshot):
    blocked = snapshot.blocked_cards
    cards = [card for card in snapshot.data['cards'] if card['id'] not in blocked]
    paths = {card['path'] for card in cards}
    topic_summaries = [
        summary for summary in snapshot.data.get('topic_summaries', [])
        if set(summary['metadata'].get('related_cards', [])).intersection(paths)
    ]
    nodes = []
    visible_nodes = set()
    for node in snapshot.data['nodes']:
        remaining = [path for path in node.get('cards', []) if path in paths]
        if remaining:
            nodes.append({**node, 'cards': remaining})
            visible_nodes.add(node['id'])
    edges = [edge for edge in snapshot.data['edges']
             if edge.get('card') in paths and edge.get('source') in visible_nodes
             and edge.get('target') in visible_nodes]
    return {**snapshot.data, 'cards': cards, 'topic_summaries': topic_summaries,
            'nodes': nodes, 'edges': edges,
            'lifecycle_event_ids': snapshot.lifecycle_event_ids,
            'read_only': True, 'notes_available': True, 'todos_available': True, 'snapshot_id': snapshot.id}


def reader_trash(root, snapshot):
    cards = {card['id']: card for card in snapshot.data['cards']}
    lifecycle = {row['object_id']: row for row in state_store.business(root)
                 if row['object_type'] == 'card' and row['field'] == 'lifecycle'}
    receipts = state_store.receipts(root)
    entries = []
    for card_id, row in lifecycle.items():
        value = row['value']
        applied = any(row['event_id'] in device_receipts for device_receipts in receipts.values())
        if value['state'] == 'active':
            if not applied and value.get('delete_id'):
                entries.append({'id': value['delete_id'], 'card_id': card_id,
                                'title': value.get('title') or Path(value['path']).stem,
                                'source_path': value['path'], 'deleted_at': row['operation_at'],
                                'status': 'pending', 'operation': 'restore_pending',
                                'location': 'trash'})
            continue
        if value['state'] == 'purged' and applied:
            continue
        if value['state'] not in ('trashed', 'purged'):
            continue
        card = cards.get(card_id)
        title = re.search(r'(?m)^#\s+(.+)$', card['text']) if card else None
        entries.append({'id': value['delete_id'], 'card_id': card_id,
                        'title': value.get('title') or (title.group(1).strip() if title else Path(value['path']).stem),
                        'source_path': value['path'], 'deleted_at': row['operation_at'],
                        'status': 'completed' if applied else 'pending',
                        'operation': value['state'],
                        'location': 'trash'})
    return sorted(entries, key=lambda entry: entry['deleted_at'] or '', reverse=True)


def tailscale_access(root):
    path = Path(root) / 'storage/runtime/reader-access.json'
    try:
        if path.is_symlink() or not path.is_file():
            return None
        value = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(value, dict):
            return None
        host, users = value.get('serve_host'), value.get('allowed_users')
        if (set(value) != {'schema_version', 'serve_host', 'allowed_users'} or value.get('schema_version') != 1 or
                not isinstance(host, str) or not re.fullmatch(r'[a-z0-9.-]+\.ts\.net', host) or
                not isinstance(users, list) or not users or
                any(not isinstance(user, str) or not re.fullmatch(r'[^\s@]+@[^\s@]+', user) for user in users)):
            return None
        return host, frozenset(user.lower() for user in users)
    except (OSError, ValueError, TypeError):
        return None


def make_server(root, port=8763):
    root = Path(root).resolve()
    serve_access = tailscale_access(root)
    note_generation = Lock()
    todo_lock = Lock()
    todo_path = root / 'storage/runtime/reader-todos.json'

    class ReaderHandler(BaseHTTPRequestHandler):
        server_version = 'MyAIMemoryReader/1.0'

        def send(self, code, body, content_type='application/json; charset=utf-8', sandbox=False):
            if not isinstance(body, bytes):
                body = json.dumps(body, ensure_ascii=False, default=str).encode('utf-8')
            self.send_response(code)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Referrer-Policy', 'no-referrer')
            if sandbox:
                self.send_header('Content-Security-Policy', "sandbox; default-src 'none'; style-src 'unsafe-inline'")
            self.end_headers()
            self.wfile.write(body)

        def allowed(self):
            port = self.server.server_port
            hosts = (f'127.0.0.1:{port}', f'localhost:{port}')
            host = self.headers.get('Host', '').lower().rstrip('.')
            origin = self.headers.get('Origin')
            if (self.client_address[0] == '127.0.0.1' and host in hosts and
                    origin in (None, *(f'http://{item}' for item in hosts))):
                return True
            if serve_access and self.client_address[0] == '127.0.0.1':
                serve_host, allowed_users = serve_access
                identity = self.headers.get('Tailscale-User-Login', '').strip().lower()
                origin_ok = origin == f'https://{serve_host}' or (self.command in ('GET', 'HEAD') and origin is None)
                if (host in (serve_host, f'{serve_host}:443') and identity in allowed_users and origin_ok):
                    return True
            self.send(403, {'error': 'Local access or an authorized Tailscale Serve identity is required'})
            return False

        def todos(self):
            payload = None
            if self.command == 'POST':
                if self.headers.get_content_type() != 'application/json':
                    self.send(415, {'error': '待办请求必须使用 JSON。'})
                    return
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= 8192:
                    self.send(413, {'error': '待办请求为空或太大。'})
                    return
                payload = json.loads(self.rfile.read(length))
                if not isinstance(payload, dict):
                    raise ValueError('Invalid todo request')

            card_todo = None
            if payload is not None and set(payload) in ({'card_id'}, {'card_id', 'note'}):
                card_id = payload['card_id']
                if not isinstance(card_id, str):
                    raise ValueError('Invalid card id')
                note = payload.get('note', '')
                if not isinstance(note, str) or len(note) > 1000:
                    raise ValueError('待办备注不能超过 1000 个字。')
                try:
                    card = Snapshot(root).card(card_id)
                except KeyError:
                    self.send(404, {'error': '这张知识卡片当前不可用。'})
                    return
                title = re.search(r'(?m)^#\s+(.+)$', card['text'])
                card_todo = {'card_id': card_id,
                             'title': (title.group(1).strip() if title else Path(card['path']).stem)[:300],
                             'note': note.strip()}

            with todo_lock:
                try:
                    items = json_read(todo_path)
                except FileNotFoundError:
                    items = []
                if payload is not None:
                    if set(payload) == {'title'}:
                        title = payload['title']
                        if not isinstance(title, str) or not 1 <= len(title.strip()) <= 300:
                            self.send(400, {'error': '请输入 1 到 300 字的待办内容。'})
                            return
                        items.append({'id': uuid.uuid4().hex, 'title': title.strip(), 'done': False})
                    elif card_todo is not None:
                        if not any(item.get('card_id') == card_todo['card_id'] for item in items):
                            items.append({'id': uuid.uuid4().hex, **card_todo, 'done': False})
                    elif set(payload) in ({'id'}, {'id', 'done'}):
                        item = next((item for item in items if item['id'] == payload['id']), None)
                        if item is None:
                            self.send(404, {'error': '这条待办已不存在。'})
                            return
                        if 'done' not in payload:
                            items.remove(item)
                        elif isinstance(payload['done'], bool):
                            item['done'] = payload['done']
                        else:
                            raise ValueError('Invalid todo status')
                    else:
                        raise ValueError('Invalid todo request')
                    json_write(todo_path, items)
            self.send(200, {'items': items})

        def dispatch(self):
            parsed = urlsplit(self.path)
            if parsed.path == '/api/v1/todos' and self.command in ('GET', 'POST'):
                self.todos()
                return
            if self.command == 'GET' and parsed.path == '/api/v1/state':
                self.send(200, state_manager.overview(root, consumer=True))
                return
            if self.command == 'GET' and parsed.path in ('/api/health', '/api/v1/status'):
                self.send(200, status(root))
                return
            if self.command == 'POST' and parsed.path not in (
                    '/api/v1/search', '/api/v1/reading-state', '/api/v1/delete-request',
                    '/api/v1/notes', '/api/v1/notes/generate', '/api/v1/notes/queue', '/api/v1/notes/delete'):
                self.send(405, {'error': 'Reader exposes no management or shutdown operations'})
                return
            path = unquote(parsed.path)
            if path == '/api/v1/reading-state':
                snapshot = Snapshot(root, check_lifecycle=False)
                reading_state.http_request(self, root, {card['id'] for card in snapshot.data['cards']},
                                           self.send, check_lifecycle=True)
                return
            snapshot = Snapshot(root)
            if self.command == 'GET' and path in ('/', '/index.html'):
                from aimemory.graph import render_graph
                body = render_graph(visible_data(root, snapshot)).encode('utf-8')
                self.send(200, body, 'text/html; charset=utf-8')
                return
            if path == '/api/v1/notes' and self.command == 'GET':
                self.send(200, {'notes': notes.list_notes(root, snapshot)})
                return
            if path in ('/api/v1/notes', '/api/v1/notes/generate', '/api/v1/notes/queue',
                        '/api/v1/notes/delete') and self.command == 'POST':
                if self.headers.get_content_type() != 'application/json':
                    raise notes.NoteError('笔记请求必须使用 JSON。', 415)
                length = int(self.headers.get('Content-Length', '0'))
                limit = notes.MAX_MARKDOWN * 6 + 8192 if path == '/api/v1/notes' else 16_384
                if not 0 < length <= limit:
                    raise notes.NoteError('笔记请求为空或太大。', 413)
                payload = json.loads(self.rfile.read(length))
                if path.endswith('/generate'):
                    if not isinstance(payload, dict) or set(payload) != {'card_ids', 'focus'}:
                        raise notes.NoteError('请提供来源卡片和关注点。')
                    if not note_generation.acquire(blocking=False):
                        raise notes.NoteError('已有笔记正在生成，请稍后再试。', 409)
                    try:
                        result = notes.generate(root, snapshot, payload['card_ids'], payload['focus'])
                    finally:
                        note_generation.release()
                elif path.endswith('/queue'):
                    result = notes.enqueue(root, snapshot, payload)
                elif path.endswith('/delete'):
                    result = notes.delete(root, payload)
                else:
                    result = notes.save(root, snapshot, payload)
                self.send(200, result)
                return
            if self.command == 'GET' and path == '/api/v1/trash':
                self.send(200, {'entries': reader_trash(root, snapshot)})
                return
            if self.command == 'POST' and path == '/api/v1/delete-request':
                if self.headers.get_content_type() != 'application/json':
                    self.send(415, {'error': 'JSON required'})
                    return
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= 8192:
                    raise ValueError('Delete request is empty or too large')
                payload = json.loads(self.rfile.read(length))
                if (not isinstance(payload, dict) or set(payload) != {'operation', 'card_id'} or
                        payload['operation'] not in ('trash', 'restore', 'purge') or
                        not state_store.valid_id(payload['card_id'])):
                    raise ValueError('Invalid delete request')
                with state_store.locked(root):
                    current = state_store.projection(
                        state_store.load(root), 'card', payload['card_id'], 'lifecycle')
                if payload['operation'] == 'trash':
                    if current['has_history'] and current['value']['state'] in ('trashed', 'purged'):
                        applied = any(current['event_id'] in device_receipts
                                      for device_receipts in state_store.receipts(root).values())
                        self.send(200 if applied else 202,
                                  {'status': 'completed' if applied else 'pending',
                                   'card_id': payload['card_id'], 'request_id': current['event_id'],
                                   'message': '删除已执行' if applied else '删除请求已提交，等待生产端自动处理'})
                        return
                    card = snapshot.card(payload['card_id'])
                    title = re.search(r'(?m)^#\s+(.+)$', card['text'])
                    request_id = uuid.uuid4().hex
                    value = {'state': 'trashed', 'path': card['path'], 'sha256': card['sha256'],
                             'delete_id': request_id,
                             'title': (title.group(1).strip() if title else Path(card['path']).stem)[:500]}
                elif payload['operation'] == 'purge':
                    if current['has_history'] and current['value']['state'] == 'purged':
                        applied = any(current['event_id'] in device_receipts
                                      for device_receipts in state_store.receipts(root).values())
                        self.send(200 if applied else 202,
                                  {'status': 'completed' if applied else 'pending',
                                   'card_id': payload['card_id'], 'request_id': current['event_id'],
                                   'event_id': current['event_id'],
                                   'message': '该卡片已永久清理' if applied else '永久清理请求已提交，等待生产端自动处理'})
                        return
                    if not current['has_history'] or current['value']['state'] != 'trashed':
                        raise ValueError('卡片尚未进入回收站')
                    value = {**current['value'], 'state': 'purged'}
                    request_id = uuid.uuid4().hex
                else:
                    if (current['has_history'] and current['value']['state'] == 'active'
                            and current['value'].get('delete_id')):
                        applied = any(current['event_id'] in device_receipts
                                      for device_receipts in state_store.receipts(root).values())
                        self.send(200 if applied else 202,
                                  {'status': 'completed' if applied else 'pending',
                                   'card_id': payload['card_id'], 'request_id': current['event_id'],
                                   'event_id': current['event_id'],
                                   'message': '恢复已执行' if applied else '恢复请求已提交，等待生产端自动处理'})
                        return
                    if not current['has_history'] or current['value']['state'] != 'trashed':
                        raise ValueError('卡片尚未进入回收站')
                    value = {**current['value'], 'state': 'active'}
                    request_id = uuid.uuid4().hex
                event_id = state_store.record(root, 'card', payload['card_id'], 'lifecycle', value, request_id)
                message = {'trash': '请求已持久保存；生产端收到后会自动执行',
                           'restore': '恢复请求已保存；生产端收到后会自动执行',
                           'purge': '永久清理请求已保存；生产端收到后会自动执行'}[payload['operation']]
                self.send(202, {'status': 'pending_delivery', 'card_id': payload['card_id'],
                                'request_id': request_id, 'event_id': event_id,
                                'message': message})
                return
            if self.command == 'POST':
                if self.headers.get_content_type() != 'application/json':
                    self.send(415, {'error': 'JSON required'})
                    return
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= 32768:
                    raise ValueError('Search body is empty or too large')
                payload = json.loads(self.rfile.read(length))
                if not isinstance(payload, dict) or set(payload) - {'query', 'high_level_keywords', 'low_level_keywords', 'top_k'}:
                    raise ValueError('Unsupported search fields')
                self.send(200, snapshot.search(**payload))
            elif path == '/api/v1/cards':
                params = parse_qs(parsed.query)
                query = params.get('q', [''])[0]
                if len(query) > 2000:
                    raise ValueError('Query is too long')
                category = params.get('category', [''])[0]
                page, size = int(params.get('page', ['1'])[0]), int(params.get('page_size', ['20'])[0])
                if page < 1 or not 1 <= size <= 100:
                    raise ValueError('Invalid pagination')
                cards = [c for c in visible_data(root, snapshot)['cards'] if
                         (not category or c['path'].split('/')[0] == category) and
                         query.casefold() in (c['text'] + c['path']).casefold()]
                self.send(200, {'snapshot_id': snapshot.id, 'total': len(cards), 'page': page,
                                'cards': cards[(page - 1) * size:page * size]})
            elif path.startswith('/api/v1/cards/'):
                card = snapshot.card(path[len('/api/v1/cards/'):])
                if card not in visible_data(root, snapshot)['cards']:
                    raise KeyError(card['id'])
                self.send(200, {'snapshot_id': snapshot.id, 'card': card})
            elif path == '/api/v1/graph':
                data = visible_data(root, snapshot)
                self.send(200, {'snapshot_id': snapshot.id, 'nodes': data['nodes'], 'edges': data['edges']})
            elif path.startswith('/source/'):
                card_path = path[len('/source/'):]
                if card_path not in {card['path'] for card in visible_data(root, snapshot)['cards']}:
                    raise KeyError(card_path)
                self.send(200, snapshot.file('cards/' + card_path).read_bytes(), 'text/markdown; charset=utf-8')
            elif path.startswith('/api/v1/sources/'):
                source_id = path[len('/api/v1/sources/'):]
                visible_sources = {source['id'] for card in visible_data(root, snapshot)['cards']
                                   for source in card.get('sources', [])}
                if source_id not in visible_sources:
                    raise KeyError(source_id)
                target, source = snapshot.source(source_id)
                self.send_response(200)
                media_type = mimetypes.guess_type(source['name'])[0] or 'application/octet-stream'
                if not (media_type.startswith(('image/', 'video/', 'audio/', 'text/')) or media_type == 'application/pdf'):
                    media_type = 'application/octet-stream'
                if source['name'].lower().endswith(('.md', '.markdown')):
                    media_type = 'text/markdown; charset=utf-8'
                self.send_header('Content-Type', media_type)
                self.send_header('Content-Length', str(source['size']))
                self.send_header('Cache-Control', 'no-store')
                self.send_header('X-Content-Type-Options', 'nosniff')
                # Archived HTML/other active content must not inherit the reader's origin privileges.
                self.send_header('Content-Security-Policy', "sandbox; default-src 'none'; style-src 'unsafe-inline'")
                self.end_headers()
                with target.open('rb') as stream:
                    for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                        self.wfile.write(chunk)
            else:
                self.send(404, {'error': 'Not found'})

        def handle_request(self):
            if not self.allowed():
                return
            try:
                self.dispatch()
            except SnapshotUnavailable as error:
                self.send(503, {'error': str(error), 'status': 'reader_unavailable'})
            except HTTPError as error:
                self.send(503, {'error': 'LightRAG rejected the query', 'upstream_status': error.code})
            except (URLError, TimeoutError):
                self.send(503, {'error': 'LightRAG unavailable; browsing does not require it'})
            except KeyError:
                self.send(404, {'error': 'Not found'})
            except notes.NoteError as error:
                self.send(error.status, {'error': str(error)})
            except (ValueError, TypeError):
                self.send(400, {'error': 'Invalid request'})
            except OSError:
                self.send(503, {'error': 'Reader files unavailable'})

        do_GET = handle_request
        do_POST = handle_request

    return ThreadingHTTPServer(('127.0.0.1', port), ReaderHandler)


def main(root=None, port=8763):
    project_root = Path(root or Path(__file__).resolve().parents[1]).resolve()
    notes.migrate(project_root)
    server = make_server(project_root, port)
    print(f'Knowledge reader listening on http://127.0.0.1:{server.server_port}', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--port', type=int, default=8763)
    args = parser.parse_args()
    main(args.root, args.port)
