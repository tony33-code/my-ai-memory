"""Regression coverage for legacy archives and index completion checks."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aimemory import archive, common, graph


class StartupRestoreTests(unittest.TestCase):
    @unittest.skipUnless(sys.platform == 'win32', 'Windows sharing violations')
    def test_atomic_write_retries_transient_sharing_violation(self):
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / 'index.html'
            target.write_text('old')
            replace = common.os.replace
            attempts = []

            def locked_once(source, destination):
                attempts.append(source)
                if len(attempts) == 1:
                    self.assertEqual(target.read_text(), 'old')
                    raise PermissionError('sharing violation')
                return replace(source, destination)

            with patch.object(common.os, 'replace', side_effect=locked_once), patch.object(common.time, 'sleep'):
                common.write(target, 'new')
            self.assertEqual(target.read_text(), 'new')
            self.assertEqual(len(attempts), 2)

    def test_failed_atomic_write_keeps_old_file_and_cleans_temporary(self):
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / 'index.html'
            target.write_text('old')
            with patch.object(common.os, 'replace', side_effect=PermissionError('locked')), \
                    patch.object(common.time, 'sleep'):
                with self.assertRaises(PermissionError):
                    common.write(target, 'new')
            self.assertEqual(target.read_text(), 'old')
            self.assertEqual(list(Path(temporary).glob('.writing-*')), [])

    def test_legacy_snapshot_is_preserved_and_rebuilt_at_exact_commit(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            work = root / 'work'
            subprocess.run(['git', 'init', str(work)], check=True, capture_output=True)
            (work / 'README.md').write_text('original source\n', encoding='utf-8')
            archive.git('add', 'README.md', cwd=work)
            archive.git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid',
                        'commit', '-m', 'fixture', cwd=work)
            commit = archive.git('rev-parse', 'HEAD', cwd=work).decode().strip()
            base = root / 'storage/repositories/example/project'
            base.mkdir(parents=True)
            mirror = base / 'mirror.git'
            archive.git('clone', '--bare', str(work), mirror)
            manifest = base / 'versions' / commit / 'manifest.json'
            manifest.parent.mkdir(parents=True)
            original = json.dumps({'kind': 'github-snapshot', 'complete': True,
                                   'commit': commit, 'content': 'old/source'}).encode()
            manifest.write_bytes(original)
            result = archive.archive_repository(root, 'https://github.com/example/project', commit,
                                                prefer_shallow=True)
            self.assertEqual(result['kind'], 'github')
            self.assertTrue(result['complete'])
            self.assertEqual(result['commit'], commit)
            self.assertEqual((root / result['legacy_manifest']).read_bytes(), original)
            self.assertEqual((root / result['readmes'][0]['path']).read_text(), 'original source\n')

    def test_accepted_submission_waits_for_matching_processed_revision(self):
        states = [{'active': {'revision': 'old', 'status': 'processed'}, 'job': {'status': 'processing'}},
                  {'active': {'revision': 'a' * 64, 'status': 'processed'}, 'job': {}}]
        with tempfile.TemporaryDirectory() as root, \
                patch.object(graph, 'curated_documents', return_value=[]), \
                patch.object(graph, 'api', return_value={'status': 'accepted_pending_processing', 'revision': 'a' * 64}), \
                patch.object(graph, 'index_status', side_effect=states), \
                patch.object(graph.time, 'sleep'):
            self.assertEqual(graph.sync(root, True, wait=True)['revision'], 'a' * 64)

    def test_failed_build_does_not_report_old_index_as_success(self):
        with tempfile.TemporaryDirectory() as root, \
                patch.object(graph, 'curated_documents', return_value=[]), \
                patch.object(graph, 'api', return_value={'revision': 'a' * 64}), \
                patch.object(graph, 'index_status', return_value={
                    'active': {'revision': 'old', 'status': 'processed'},
                    'job': {'revision': 'a' * 64, 'status': 'failed', 'error': 'embedding unavailable'}}):
            with self.assertRaisesRegex(ValueError, 'embedding unavailable'):
                graph.sync(root, True, wait=True)


if __name__ == '__main__':
    unittest.main()
