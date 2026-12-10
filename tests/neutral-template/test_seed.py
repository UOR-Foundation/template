"""Producer-only qualification of the committed, exported neutral seed."""
import io
import os
import posixpath
import re
import subprocess
import tarfile
import tempfile
import unittest
from pathlib import Path

from test_baseline import SCRIPT, ZERO

ROOT = Path(os.environ.get('SEED_TEST_ROOT', Path(__file__).resolve().parents[2]))
FORBIDDEN = ('app', 'model', 'features', '.qortara', '.mcp.json', 'template.lock',
             'template-contract.json', '.github/CODEOWNERS')
PRODUCER_RECORD = re.compile(r'@afflom\b|@humuhumu33\b|external-instruction-lock-8931c560d6673f1b327e')


def git(root, *args, text=True):
    return subprocess.run(['git', '--no-replace-objects', *args], cwd=root,
                          check=True, capture_output=True, text=text).stdout


def archive(root, target):
    raw = git(root, 'archive', '--format=tar', 'HEAD:seed', text=False)
    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        members = tar.getmembers()
        seen = set()
        for member in members:
            name = member.name.rstrip('/')
            parts = name.split('/')
            if (not name or any(p in ('', '.', '..') for p in parts)
                    or '\\' in name or name in seen
                    or not (member.isdir() or member.isfile())):
                raise ValueError('Invalid archive entry: ' + name)
            if any(name == p or name.startswith(p + '/') for p in FORBIDDEN):
                raise ValueError('Producer or technology-specific path: ' + name)
            if member.isfile() and member.mode & 0o111:
                raise ValueError('Unexpected executable seed entry: ' + name)
            seen.add(name)
        tar.extractall(target, filter='data')
    # Git attributes can alter archive output. Bind the exported regular files
    # to the committed seed tree instead of trusting archive presence alone.
    expected = {}
    for entry in git(root, 'ls-tree', '-rz', 'HEAD:seed', text=False).split(b'\0'):
        if not entry:
            continue
        metadata, path = entry.split(b'\t', 1)
        mode, kind, oid = metadata.split()
        if mode != b'100644' or kind != b'blob':
            raise ValueError('Nonregular committed seed entry: ' + repr(path))
        expected[path.decode('utf-8')] = oid.decode('ascii')
    actual = {p.relative_to(target).as_posix(): p for p in target.rglob('*') if p.is_file()}
    if set(actual) != set(expected):
        raise ValueError('Exported paths differ from committed seed')
    for name, path in actual.items():
        if path.read_bytes() != git(root, 'cat-file', 'blob', expected[name], text=False):
            raise ValueError('Exported bytes differ from committed seed: ' + name)


class SeedTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        archive(ROOT, self.root)

    def test_export_is_self_contained(self):
        for path in self.root.rglob('*.md'):
            relative = path.relative_to(self.root).as_posix()
            content = path.read_text(encoding='utf-8')
            self.assertIsNone(PRODUCER_RECORD.search(content), relative)
            for link in re.findall(r'\]\(([^)\s]+)\)', content):
                if re.match(r'^https?://', link) or link.startswith('#'):
                    continue
                destination = posixpath.normpath(posixpath.join(posixpath.dirname(relative), link.split('#')[0]))
                self.assertFalse(destination.startswith('../') or destination == '..' or destination.startswith('/'), (relative, link))
                self.assertTrue((self.root / destination).exists(), (relative, link))

    def test_actual_seed_bootstrap_and_docs_change(self):
        self.assertFalse((self.root / 'seed').exists())
        self.assertTrue((self.root / '.github/workflows/repository-baseline.yml').is_file())
        git(self.root, 'init', '-q', '-b', 'main')
        git(self.root, 'config', 'user.name', 'Seed fixture')
        git(self.root, 'config', 'user.email', 'seed@example.invalid')
        git(self.root, 'add', '-A')
        git(self.root, 'commit', '-qm', 'initial seed')
        base = git(self.root, 'rev-parse', 'HEAD').strip()
        def gate(event, before, head):
            env = {**os.environ, 'EVENT': event, 'PR_BASE': before,
                   'PUSH_BASE': before, 'HEAD_SHA': head}
            result = subprocess.run(['bash', '-c', SCRIPT], cwd=self.root,
                                    env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        gate('push', ZERO, base)
        with (self.root / 'README.md').open('a', encoding='utf-8') as handle:
            handle.write('\nAn ordinary documentation change.\n')
        git(self.root, 'add', 'README.md')
        git(self.root, 'commit', '-qm', 'docs change')
        gate('pull_request', base, git(self.root, 'rev-parse', 'HEAD').strip())


if __name__ == '__main__':
    unittest.main(verbosity=2)
