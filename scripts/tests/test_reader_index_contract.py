"""Exercise the real adapter search handler without booting Docker or a generation model."""
import ast
import asyncio
from pathlib import Path
from types import SimpleNamespace
import unittest

from pydantic import BaseModel, Field, ValidationError


class Rejected(Exception):
    def __init__(self, status, message):
        self.status_code = status
        super().__init__(message)


def adapter_search():
    # Load the actual handler/model while leaving upstream server initialization in Docker.
    path = Path(__file__).resolve().parents[2] / 'deploy/lightrag/codex_server.py'
    tree = ast.parse(path.read_text(encoding='utf-8'))
    nodes = [node for node in tree.body if isinstance(node, (ast.ClassDef, ast.AsyncFunctionDef))
             and node.name in ('Retrieval', 'search')]
    for node in nodes:
        node.decorator_list = []
    namespace = {'BaseModel': BaseModel, 'Field': Field, 'HTTPException': Rejected,
                 'QueryParam': lambda **kwargs: kwargs}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path), 'exec'), namespace)
    return namespace


class ReaderIndexContractTests(unittest.IsolatedAsyncioTestCase):
    async def test_wrong_revision_is_rejected_before_backend_query(self):
        namespace = adapter_search()
        called = []
        async def query(*args):
            called.append(args)
        namespace.update(lock=asyncio.Lock(), active_manifest={'revision': 'b' * 64},
                         proxies=[SimpleNamespace(target=SimpleNamespace(aquery_data=query))])
        request = namespace['Retrieval'](query='q', expected_revision='a' * 64)
        with self.assertRaises(Rejected) as rejected:
            await namespace['search'](request)
        self.assertEqual(rejected.exception.status_code, 409)
        self.assertEqual(called, [])

    async def test_query_sources_and_revision_stay_pinned_during_index_switch(self):
        namespace = adapter_search()
        lock = asyncio.Lock()
        entered, finish = asyncio.Event(), asyncio.Event()
        async def query(*args):
            self.assertTrue(lock.locked())
            entered.set()
            await finish.wait()
            return {'data': {'references': [{'file_path': 'example.md'}]}}
        namespace.update(lock=lock, active_manifest={
            'revision': 'a' * 64, 'documents': [{'id': 'example', 'path': 'tools/example.md'}]},
            proxies=[SimpleNamespace(target=SimpleNamespace(aquery_data=query))])
        async def switch():
            async with lock:
                namespace['active_manifest'] = {'revision': 'b' * 64, 'documents': []}
        task = asyncio.create_task(namespace['search'](namespace['Retrieval'](
            query='q', expected_revision='a' * 64)))
        await asyncio.wait_for(entered.wait(), timeout=2)
        switch_task = asyncio.create_task(switch())
        finish.set()
        result = await asyncio.wait_for(task, timeout=2)
        await switch_task
        self.assertEqual(result['revision'], 'a' * 64)
        self.assertEqual(result['data']['references'][0]['file_path'], 'tools/example.md')
        self.assertFalse(result['generation_enabled'])

    async def test_revision_and_existing_input_limits(self):
        model = adapter_search()['Retrieval']
        for kwargs in ({'expected_revision': 'invalid'}, {'query': 'q' * 2001},
                       {'top_k': 51}, {'hl_keywords': ['x'] * 31}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValidationError):
                model(**{'query': 'q', **kwargs})


if __name__ == '__main__':
    unittest.main()
