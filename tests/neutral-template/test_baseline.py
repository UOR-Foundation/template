import os
import subprocess
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKFLOW = Path(os.environ.get('WORKFLOW', HERE.parents[1] / 'seed/.github/workflows/repository-baseline.yml'))
# Extract the single reviewed inline shell block; no third-party test dependency.
lines = WORKFLOW.read_text().splitlines()
starts = [i for i, line in enumerate(lines) if line == '        run: |']
assert len(starts) == 1, 'expected one shell block'
body = lines[starts[0]+1:]
assert body and all(not line or line.startswith('          ') for line in body), 'unexpected workflow layout'
SCRIPT = '\n'.join(line[10:] if line else '' for line in body)
FILES = 'README.md AGENTS.md CLAUDE.md GOVERNANCE.md SECURITY.md ARCHITECTURE_INDEX.md docs/README.md VERIFICATION.md LICENSE CONTRIBUTING.md CODE_OF_CONDUCT.md'.split()
ZERO = '0' * 40

class BaselineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'repo'
        self.root.mkdir()
        self.git('init', '-q', '-b', 'main')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        for name in FILES:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('# Fixture\n')
        self.base = self.commit('seed')
    def git(self, *args):
        return subprocess.run(['git', *args], cwd=self.root, check=True, capture_output=True, text=True).stdout.strip()
    def commit(self, message):
        self.git('add', '-A')
        self.git('commit', '-qm', message)
        return self.git('rev-parse', 'HEAD')
    def run_gate(self, *, event='pull_request', base=None, head=None):
        env = {**os.environ, 'EVENT':event, 'PR_BASE':base or self.base, 'PUSH_BASE':base or self.base, 'HEAD_SHA':head or self.git('rev-parse','HEAD')}
        return subprocess.run(['bash','-c',SCRIPT], cwd=self.root, env=env, capture_output=True, text=True)
    def assertPass(self, r):
        self.assertEqual(r.returncode, 0, r.stdout+r.stderr)
    def assertRefuse(self,r):
        self.assertNotEqual(r.returncode, 0, 'unexpected acceptance: '+r.stdout+r.stderr)
    def test_initial_push(self): self.assertPass(self.run_gate(event='push',base=ZERO))
    def test_docs_change(self):
        (self.root/'README.md').write_text('# Improved\n\nDocumentation.\n'); self.commit('docs'); self.assertPass(self.run_gate())
    def test_native_code_not_executed(self):
        (self.root/'app.py').write_text('raise SystemExit(99)\n'); self.commit('consumer code'); self.assertPass(self.run_gate())
    def test_changed_whitespace(self):
        (self.root/'README.md').write_text('# Trailing  \n'); self.commit('whitespace'); self.assertRefuse(self.run_gate())
    def test_missing_document(self):
        (self.root/'GOVERNANCE.md').unlink(); self.commit('missing'); self.assertRefuse(self.run_gate())
    def test_empty_document(self):
        (self.root/'GOVERNANCE.md').write_bytes(b''); self.commit('empty'); self.assertRefuse(self.run_gate())
    def test_leaf_symlink(self):
        (self.root/'GOVERNANCE.md').unlink(); (self.root/'GOVERNANCE.md').symlink_to('README.md'); self.commit('symlink'); self.assertRefuse(self.run_gate())
    def test_parent_symlink(self):
        (self.root/'docs'/'README.md').unlink(); (self.root/'docs').rmdir(); other=Path(self.tmp.name)/'outside'; other.mkdir(); (other/'README.md').write_text('Foreign\n'); (self.root/'docs').symlink_to(other, target_is_directory=True); self.commit('redirected directory'); self.assertRefuse(self.run_gate())
    def test_untracked_required_document(self):
        (self.root/'GOVERNANCE.md').unlink(); self.commit('removed'); (self.root/'GOVERNANCE.md').write_text('Untracked\n'); self.assertRefuse(self.run_gate())
    def test_non_ancestor_base(self):
        self.git('checkout', '-qb', 'alternate')
        (self.root/'README.md').write_text('# Other branch\n')
        other = self.commit('unrelated branch tip')
        self.git('checkout', '-q', 'main')
        (self.root/'README.md').write_text('# Main branch\n')
        self.commit('main update')
        self.assertRefuse(self.run_gate(base=other))
    def test_wrong_head(self): self.assertRefuse(self.run_gate(head='1'*40))
    def test_missing_base(self): self.assertRefuse(self.run_gate(base='1'*40))
    def test_invalid_base(self): self.assertRefuse(self.run_gate(base='main'))
    def test_zero_pr_base(self): self.assertRefuse(self.run_gate(base=ZERO))
    def test_invalid_event(self): self.assertRefuse(self.run_gate(event='workflow_dispatch'))
    def test_push(self):
        (self.root/'README.md').write_text('# New\n'); self.commit('update'); self.assertPass(self.run_gate(event='push'))

    def test_whitespace_only_document(self):
        (self.root/'GOVERNANCE.md').write_text('\n\n'); self.commit('blank'); self.assertRefuse(self.run_gate())
    def test_binary_document(self):
        (self.root/'GOVERNANCE.md').write_bytes(b'Fake policy\x00\n'); self.commit('binary'); self.assertRefuse(self.run_gate())
    def test_replacement_commit_cannot_hide_missing_document(self):
        (self.root/'GOVERNANCE.md').unlink(); broken=self.commit('missing policy')
        self.git('replace',broken,self.base)
        self.assertRefuse(self.run_gate())
    def test_real_pr_merge_commit(self):
        self.git('checkout','-qb','topic'); (self.root/'README.md').write_text('# Topic\n'); self.commit('topic')
        self.git('checkout','-q','main'); (self.root/'new.md').write_text('# Base advance\n'); base=self.commit('base advances')
        self.git('merge','--no-ff','-qm','test merge','topic'); self.assertPass(self.run_gate(base=base))
    def test_binary_after_long_text(self):
        (self.root/'GOVERNANCE.md').write_bytes(b'Policy\n'*20000+b'\x00'); self.commit('late NUL'); self.assertRefuse(self.run_gate())
    def test_invalid_utf8(self):
        (self.root/'GOVERNANCE.md').write_bytes(b'Policy\xff\n'); self.commit('invalid UTF8'); self.assertRefuse(self.run_gate())
    def test_unicode_document(self):
        (self.root/'GOVERNANCE.md').write_text('# Règles – 日本語\n'); self.commit('unicode'); self.assertPass(self.run_gate())
    def test_replacement_commit_cannot_change_content_with_ancestor(self):
        (self.root/'GOVERNANCE.md').write_text('# Valid policy\n'); good=self.commit('valid policy')
        (self.root/'GOVERNANCE.md').unlink(); broken=self.commit('missing policy')
        self.git('replace',broken,good)
        self.assertRefuse(self.run_gate())
if __name__=='__main__': unittest.main(verbosity=2)
