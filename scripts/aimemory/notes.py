"""Personal notes created explicitly from the reader's checked snapshot."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote
from uuid import uuid4

from . import reading_state, state_store
from .common import digest, inside, json_read, json_write, now

MAX_CARDS = 8
MAX_MARKDOWN = 120_000
HEX_ID = re.compile(r'[a-f0-9]{32}')
NOTE_SKILL = Path(__file__).resolve().parents[2] / '.agents/skills/my-ai-memory-notes/SKILL.md'
PROJECT_MANIFEST = re.compile(r'storage/repositories/([a-z0-9_][a-z0-9_.-]*/[a-z0-9_][a-z0-9_.-]*)/'
                              r'versions/([a-f0-9]{40}|[a-f0-9]{64})/manifest\.json')
IMAGE_SUFFIXES = ('.png', '.jpg', '.jpeg', '.webp', '.svg', '.gif', '.avif')
CODE_SUFFIXES = ('.py', '.js', '.mjs', '.ts', '.tsx', '.jsx', '.go', '.rs', '.c', '.cc', '.cpp',
                 '.h', '.hpp', '.cu', '.hip', '.java', '.kt', '.cs', '.swift', '.rb', '.php', '.vue', '.sh', '.ps1')
ENTRY_NAMES = {'main', '__main__', 'app', 'server', 'cli', 'index', 'lib', 'engine', 'pipeline'}
BUILD_FILES = {'pyproject.toml', 'package.json', 'go.mod', 'cargo.toml', 'cmakelists.txt', 'dockerfile'}
IGNORED_DIRS = {'tests', 'test', 'fixtures', 'node_modules', 'vendor', 'dist', 'build', 'third_party'}


class NoteError(ValueError):
    def __init__(self, message, status=400):
        super().__init__(message)
        self.status = status


def selected_cards(snapshot, ids, events, *, require_read=False):
    if (not isinstance(ids, list) or not 1 <= len(ids) <= MAX_CARDS
            or not all(state_store.valid_id(value) for value in ids) or len(set(ids)) != len(ids)):
        raise NoteError(f'请选择 1–{MAX_CARDS} 张不同的卡片。')
    cards = []
    for card_id in ids:
        lifecycle = state_store.projection(events, 'card', card_id, 'lifecycle')
        if lifecycle['has_history'] and lifecycle['value']['state'] != 'active':
            raise NoteError('来源卡片已移出知识库。', 409)
        try:
            cards.append(snapshot.card(card_id))
        except KeyError as error:
            raise NoteError('当前阅读快照中缺少来源卡片。', 409) from error
        if require_read and not reading_state.state(events, card_id)['is_read']:
            raise NoteError('合成笔记需要选择已读卡片。', 409)
    return cards


def references(cards):
    return [{key: card[key] for key in ('id', 'path', 'sha256')} for card in cards]


def project_evidence(root, manifest_path, card_text, focus, allowance):
    match = PROJECT_MANIFEST.fullmatch(manifest_path)
    if not match:
        return None
    slug, commit = match.groups()
    mirror_path = f'storage/repositories/{slug}/mirror.git'
    url = f'https://github.com/{slug}'
    try:
        manifest_file = inside(root, manifest_path)
        mirror = inside(root, mirror_path)
        if manifest_file != root / manifest_path or mirror != root / mirror_path or not mirror.is_dir():
            return None
        manifest = json_read(manifest_file)
        if (not isinstance(manifest, dict) or manifest.get('kind') != 'github' or manifest.get('complete') is not True
                or manifest.get('commit') != commit or manifest.get('url') != url or manifest.get('mirror') != mirror_path):
            return None

        # Read pinned Git objects locally. Do not check out code or fetch missing objects.
        def read_git(*args):
            return subprocess.run(
                ['git', '--no-replace-objects', '--git-dir', str(mirror), *args], stdin=subprocess.DEVNULL,
                capture_output=True, timeout=4, check=True,
                env={**os.environ, 'GIT_NO_LAZY_FETCH': '1', 'GIT_TERMINAL_PROMPT': '0'},
            ).stdout

        tree = read_git('ls-tree', '-r', '-l', '-z', commit)
        terms = set(re.findall(r'[a-z][a-z0-9_]{2,}', focus.lower()))
        images, candidates = [], []
        for row in filter(None, tree.split(b'\0')):
            info, path = row.decode('utf-8', errors='replace').split('\t', 1)
            mode, kind, oid, size = info.split()
            if mode not in ('100644', '100755') or kind != 'blob':
                continue
            parts = path.lower().split('/')
            name = parts[-1]
            if name.endswith(IMAGE_SUFFIXES):
                if len(images) < 12 and (path in card_text or re.search(r'architec|diagram|pipeline|workflow|sequence|data.?flow', name)):
                    images.append({'path': path, 'url': f'https://raw.githubusercontent.com/{slug}/{commit}/{quote(path)}'})
                continue
            if int(size) > 192_000 or any(part.startswith('.') or part in IGNORED_DIRS for part in parts):
                continue
            stem = name.rsplit('.', 1)[0]
            design_doc = name.endswith('.md') and re.search(r'architec|design|internals|protocol|implementation', stem)
            is_code = name.endswith(CODE_SUFFIXES)
            if not (is_code or name in BUILD_FILES or design_doc):
                continue
            is_test = stem.startswith(('test_', 'test-')) or stem.endswith(('_test', '.test', '.spec'))
            score = (6 * (path in card_text) + 3 * len(terms.intersection(re.findall(r'[a-z][a-z0-9_]{2,}', path.lower())))
                     + 3 * bool(design_doc) + 2 * (stem in ENTRY_NAMES) + (name in BUILD_FILES) - 4 * is_test)
            candidates.append((-score, len(parts), path, oid, is_code and not is_test))

        files = []
        ranked = sorted(candidates)
        implementation = [item for item in ranked if item[4]][:3]
        # Keep room for implementation when design documents dominate the matches.
        for _, _, path, oid, _ in list(dict.fromkeys(implementation + ranked[:8]))[:8]:
            if allowance <= 0:
                break
            content = read_git('cat-file', 'blob', oid).decode('utf-8-sig', errors='replace')
            if not content.strip() or '\0' in content or content.startswith('version https://git-lfs.github.com/spec/v1'):
                continue
            excerpt = content[:min(7_000, allowance)]
            files.append({'path': path, 'url': f'{url}/blob/{commit}/{quote(path)}',
                          'text': excerpt, 'excerpt_only': len(excerpt) < len(content)})
            allowance -= len(excerpt)
        return {'url': url, 'files': files, 'image_candidates': images}
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def evidence(snapshot, cards, focus):
    materials = []
    allowance = 140_000 // len(cards)
    seen = set()
    for card in cards:
        text = card['text']
        project_paths = [path for path in card.get('metadata', {}).get('archive_manifests', [])
                         if PROJECT_MANIFEST.fullmatch(path)][:2]
        project_allowance = allowance // (2 * max(1, len(project_paths)))
        projects = [project for path in project_paths
                    if (project := project_evidence(snapshot.root, path, text, focus, project_allowance))]
        project_chars = sum(len(file['text']) for project in projects for file in project['files'])
        text_allowance = allowance - project_chars
        material = {
            'card': card['path'], 'card_markdown': text[:text_allowance],
            'card_excerpt_only': len(text) > text_allowance, 'archived_text': [], 'projects': projects,
            'source_images': [{'name': source['name'], 'url': '/api/v1/sources/' + source['id']}
                              for source in card.get('sources', []) if source['name'].lower().endswith(IMAGE_SUFFIXES)][:12],
        }
        remaining = max(0, text_allowance - len(text))
        for source in card.get('sources', []):
            if not remaining:
                break
            if source['id'] in seen or not source['name'].lower().endswith(('.md', '.markdown', '.txt')):
                continue
            path, details = snapshot.source(source['id'])
            with path.open(encoding='utf-8-sig', errors='replace') as stream:
                text = stream.read(remaining + 1)
            material['archived_text'].append({'name': source['name'], 'path': details.get('path', source['name']),
                                               'excerpt_only': len(text) > remaining, 'text': text[:remaining]})
            if len(text) <= remaining:
                seen.add(source['id'])
            remaining -= min(remaining, len(text))
        materials.append(material)
    return materials


def diagram_guidance():
    codex_home = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex')
    diagram_skill = codex_home / 'skills/diagram-design'
    try:
        instructions = (diagram_skill / 'SKILL.md').read_text(encoding='utf-8-sig')
        style = (diagram_skill / 'references/style-guide.md').read_text(encoding='utf-8-sig')
    except (OSError, UnicodeError):
        return '本机没有可读的 diagram-design 参考。这篇省略生成图示。'
    sections = re.split(r'\n(?=#{2,3} )', instructions + '\n' + style)
    headings = ('## 1. Philosophy', '## 2. When to Use', '## 3. Selection',
                '### Mandatory connector rules', '## 7. Layout & Spacing', '### Complexity budget',
                '### Accessible SVG contract', '### Semantic roles\n', '## Typography',
                '## Stroke, radius, spacing', '## Node type → treatment')
    if not any(section.startswith('### Semantic roles\n') for section in sections):
        return '本机没有可读的 diagram-design 配色。这篇省略生成图示。'
    return ('以下是本机 diagram-design 的布局与配色参考。通用规则中的 coral 指配色表的 accent。'
            '按笔记 Skill 输出静态图示，无需运行命令。\n\n'
            + '\n\n'.join(section.strip() for section in sections if section.startswith(headings)))


def generate(root, snapshot, ids, focus, *, check_read=True):
    if not isinstance(focus, str) or len(focus) > 1000:
        raise NoteError('关注点最多 1000 字。')
    executable = shutil.which('codex')
    if executable is None:
        raise NoteError('阅览服务找不到 Codex CLI。请在本机登录 Codex 后重启阅览服务。', 503)
    with state_store.locked(root):
        cards = selected_cards(snapshot, ids, state_store.load(root),
                               require_read=check_read and isinstance(ids, list) and len(ids) > 1)
    prompt = '\n\n'.join((
        NOTE_SKILL.read_text(encoding='utf-8-sig'),
        diagram_guidance(),
        '本次笔记输入（JSON）\n' + json.dumps({'focus': focus, 'materials': evidence(snapshot, cards, focus)}, ensure_ascii=False),
    ))
    try:
        with TemporaryDirectory(prefix='memory-note-') as folder:
            process = subprocess.run(
                [executable, '-a', 'never', 'exec', '--ignore-user-config', '--ignore-rules', '--ephemeral',
                 '--sandbox', 'read-only', '--skip-git-repo-check', '--disable', 'shell_tool',
                 '--disable', 'unified_exec', '--disable', 'hooks', '-c', 'web_search="disabled"',
                 '-c', 'project_doc_max_bytes=0', '--color', 'never', '-'],
                input=prompt, encoding='utf-8', errors='replace', capture_output=True, cwd=folder,
                timeout=300, check=False,
            )
    except subprocess.TimeoutExpired as error:
        raise NoteError('Codex 生成超时，可以重试。', 504) from error
    markdown = process.stdout.strip()
    if process.returncode or not markdown or len(markdown) > MAX_MARKDOWN:
        raise NoteError('Codex 未返回可保存的草稿。请检查本机 Codex 登录和网络后重试。', 502)
    if set(ids).intersection(snapshot.check_current()):
        raise NoteError('生成期间有来源卡片移出知识库。', 409)
    return {'markdown': markdown, 'sources': references(cards)}


def note_files(root):
    return (path for path in inside(root, 'storage/notes').glob('*.json')
            if HEX_ID.fullmatch(path.stem) and not path.is_symlink())


def note_location(root, note_id):
    folder = inside(root, 'storage/state/notes') / note_id
    if folder.is_symlink():
        raise NoteError('笔记同步路径无效。')
    return folder


def note_revisions(root, note_id):
    folder = note_location(root, note_id)
    legacy = inside(root, 'storage/notes') / (note_id + '.json')
    yield from (path for path in folder.glob('*.json') if HEX_ID.fullmatch(path.stem) and not path.is_symlink())
    if legacy.is_file() and not legacy.is_symlink():
        yield legacy


def get_note(root, note_id):
    if note_location(root, note_id).with_suffix('.deleted').exists():
        return None
    latest = None
    for path in note_revisions(root, note_id):
        try:
            note = json_read(path)
        except FileNotFoundError:
            continue
        if note['id'] != note_id:
            raise NoteError('笔记同步文件的编号无效。')
        note.setdefault('revision', digest(json.dumps(note, sort_keys=True, ensure_ascii=False))[:32])
        order = (note['version'], note['updated_at'], note['revision'])
        if latest is None or order > latest[0]:
            latest = (order, note)
    return latest[1] if latest else None


def write_note(root, note):
    note = {**note, 'revision': uuid4().hex}
    json_write(note_location(root, note['id']) / (note['revision'] + '.json'), note)
    return note


def migrate(root):
    with state_store.locked(root):
        count = 0
        for path in note_files(root):
            folder = note_location(root, path.stem)
            if folder.with_suffix('.deleted').exists():
                continue
            # A deterministic filename makes copying legacy notes safe to repeat on either machine.
            note = json_read(path)
            revision = digest(json.dumps(note, sort_keys=True, ensure_ascii=False))[:32]
            target = folder / (revision + '.json')
            if not target.exists():
                json_write(target, {**note, 'revision': revision})
                count += 1
        return count


def stored_notes(root):
    ids = {path.stem for path in note_files(root)}
    ids.update(path.name for path in inside(root, 'storage/state/notes').glob('*')
               if HEX_ID.fullmatch(path.name) and path.is_dir() and not path.is_symlink())
    for note_id in sorted(ids):
        note = get_note(root, note_id)
        if note is not None:
            yield note


def list_notes(root, snapshot):
    visible = {card['id'] for card in snapshot.data['cards']} - snapshot.check_current().keys()
    return sorted((note for note in stored_notes(root) if all(source['id'] in visible for source in note['sources'])),
                  key=lambda note: note['updated_at'], reverse=True)


def title_of(markdown, fallback):
    heading = re.search(r'(?m)^#\s+([^\n]+)', markdown)
    return (heading[1].strip() if heading else fallback)[:160]


def note_title_of(markdown, fallback):
    title = title_of(markdown, fallback)
    cleaned = re.sub(r'^技术笔记\s*[:：·—-]?\s*', '', title)
    cleaned = re.sub(r'\s*[:：·—-]?\s*技术笔记$', '', cleaned).strip()
    return (cleaned or title)[:160]


def enqueue(root, snapshot, payload):
    if not isinstance(payload, dict) or set(payload) != {'id', 'card_ids', 'focus'}:
        raise NoteError('请提供来源卡片和关注点。')
    note_id, ids, focus = (payload[key] for key in ('id', 'card_ids', 'focus'))
    if not isinstance(note_id, str) or not HEX_ID.fullmatch(note_id) or not isinstance(focus, str) or len(focus) > 1000:
        raise NoteError('笔记请求的编号或关注点无效。')
    with state_store.locked(root):
        if note_location(root, note_id).with_suffix('.deleted').exists():
            raise NoteError('笔记已删除。', 409)
        previous = get_note(root, note_id)
        if previous:
            if previous.get('focus') == focus and [source['id'] for source in previous['sources']] == ids:
                return previous
            raise NoteError('此笔记请求已存在。', 409)
        cards = selected_cards(snapshot, ids, state_store.load(root), require_read=isinstance(ids, list) and len(ids) > 1)
        timestamp = now()
        title = '、'.join(title_of(card['text'], card['path']) for card in cards)[:160]
        note = {'id': note_id, 'version': 0, 'status': 'queued', 'title': title, 'focus': focus,
                'sources': references(cards), 'created_at': timestamp, 'updated_at': timestamp}
        return write_note(root, note)


def save(root, snapshot, payload, *, draft=False):
    required = {'id', 'version', 'markdown', 'sources'}
    if not isinstance(payload, dict) or not required <= payload.keys() <= required | {'base_revision'}:
        raise NoteError('笔记字段无效。')
    note_id, version, markdown, sources = (payload[key] for key in ('id', 'version', 'markdown', 'sources'))
    if (not isinstance(note_id, str) or not HEX_ID.fullmatch(note_id)
            or type(version) is not int or version < 0 or not isinstance(markdown, str)
            or not 1 <= len(markdown.strip()) <= MAX_MARKDOWN or not isinstance(sources, list)
            or any(not isinstance(source, dict) or set(source) != {'id', 'path', 'sha256'} for source in sources)):
        raise NoteError('笔记为空或字段无效。')
    markdown = markdown.strip()
    base_revision = payload.get('base_revision')
    if base_revision is not None and (not isinstance(base_revision, str) or not HEX_ID.fullmatch(base_revision)):
        raise NoteError('笔记版本无效。')
    with state_store.locked(root):
        cards = selected_cards(snapshot, [source['id'] for source in sources], state_store.load(root))
        try:
            active = json_read(inside(root, 'storage/read-releases/active.json'))
        except FileNotFoundError as error:
            raise NoteError('阅读快照已切换，请重新打开阅览页。', 409) from error
        if active['snapshot_id'] != snapshot.id:
            raise NoteError('阅读快照已切换，请重新打开阅览页。', 409)
        if note_location(root, note_id).with_suffix('.deleted').exists():
            raise NoteError('笔记已删除。', 409)
        previous = get_note(root, note_id)
        status = 'draft' if draft else 'saved'
        if (previous and previous['version'] == version + 1 and previous.get('markdown') == markdown
                and previous['sources'] == sources and previous.get('status', 'saved') == status):
            return previous
        is_queued = bool(previous and previous.get('status') == 'queued')
        if is_queued != draft:
            raise NoteError('当前笔记的生成状态已改变。', 409)
        if (previous['version'] if previous else 0) != version:
            raise NoteError('笔记有更新，请保留你的修改并重新打开笔记。', 409)
        if base_revision is not None and (previous is None or previous['revision'] != base_revision):
            raise NoteError('另一台设备更新了笔记，请保留你的修改并重新打开。', 409)
        if sources != (previous['sources'] if previous and not draft else references(cards)):
            raise NoteError('笔记来源已变化，请重新生成草稿。', 409)
        if draft and [source['id'] for source in previous['sources']] != [source['id'] for source in sources]:
            raise NoteError('排队的来源卡片已改变。', 409)
        updated = now()
        note = {'id': note_id, 'version': version + 1,
                'status': status, 'title': note_title_of(markdown, markdown.splitlines()[0]),
                'markdown': markdown, 'sources': sources,
                'created_at': previous['created_at'] if previous else updated, 'updated_at': updated}
        if previous and 'focus' in previous:
            note['focus'] = previous['focus']
        return write_note(root, note)


def process_pending(root):
    from .reader import Snapshot

    result = {'generated': [], 'pending': []}
    with state_store.locked(root, name='notes-batch'):
        queue = sorted((note for note in stored_notes(root) if note.get('status') == 'queued'),
                       key=lambda note: note['created_at'])
        for note in queue:
            try:
                current = get_note(root, note['id'])
                if current is None or current['revision'] != note['revision']:
                    continue
                snapshot = Snapshot(root)
                ids = [source['id'] for source in note['sources']]
                generated = generate(root, snapshot, ids, note['focus'], check_read=False)
                saved = save(root, snapshot, {**generated, 'id': note['id'], 'version': 0,
                                              'base_revision': note['revision']}, draft=True)
                result['generated'].append({'id': saved['id'], 'title': saved['title']})
            except (OSError, ValueError, TimeoutError) as error:
                message = str(error) if isinstance(error, ValueError) else '本机文件或服务暂不可用。'
                with state_store.locked(root):
                    current = get_note(root, note['id'])
                    if current and current['revision'] == note['revision']:
                        write_note(root, {**note, 'last_error': message, 'updated_at': now()})
                result['pending'].append({'id': note['id'], 'title': note['title'], 'error': message})
    return result


def delete_note(root, note_id):
    marker = note_location(root, note_id).with_suffix('.deleted')
    if not marker.exists():
        if get_note(root, note_id) is None:
            raise KeyError(note_id)
        json_write(marker, {'id': note_id})
    for path in note_revisions(root, note_id):
        path.unlink(missing_ok=True)


def delete(root, payload):
    if (not isinstance(payload, dict) or set(payload) != {'id'} or not isinstance(payload['id'], str)
            or not HEX_ID.fullmatch(payload['id'])):
        raise NoteError('笔记编号无效。')
    with state_store.locked(root):
        delete_note(root, payload['id'])
    return {'id': payload['id'], 'status': 'deleted'}


def purge(root, card_paths):
    with state_store.locked(root):
        for note in stored_notes(root):
            if any(source['path'] in card_paths for source in note['sources']):
                delete_note(root, note['id'])
