import os, pathlib, subprocess, tempfile, shutil, unittest
HERE=pathlib.Path(__file__).resolve().parent
SOURCE=pathlib.Path(os.environ.get('ROOT_TEST_SOURCE', HERE.parents[1]))
WORKFLOW=pathlib.Path(os.environ.get('ROOT_WORKFLOW',SOURCE/'.github/workflows/neutral-template.yml'))
lines=WORKFLOW.read_text().splitlines()
starts=[i for i,line in enumerate(lines) if line=='        run: |']
assert len(starts)==1, 'expected exactly one inline producer shell block'
body=[]
for line in lines[starts[0]+1:]:
 if line and not line.startswith('          '): break
 body.append(line[10:] if line else '')
assert body, 'missing producer shell body'
SCRIPT='\n'.join(body)
class Tests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup); self.p=pathlib.Path(self.temp.name)
  shutil.copytree(SOURCE/'seed',self.p,dirs_exist_ok=True)
  shutil.copytree(SOURCE/'seed',self.p/'seed')
  shutil.copytree(SOURCE/'tests',self.p/'tests',ignore=shutil.ignore_patterns('__pycache__'))
  (self.p/'.github/CODEOWNERS').write_text('* @fixture-owner\n'); (self.p/'MAINTAINERS.md').write_text('# Fixture maintainer\n')
  self.git('init','-qb','main');self.git('config','user.name','Fixture');self.git('config','user.email','fixture@example.invalid');self.base=self.commit('initial')
 def git(self,*args):return subprocess.run(['git',*args],cwd=self.p,check=True,capture_output=True,text=True).stdout.strip()
 def commit(self,msg):self.git('add','-A');self.git('commit','-qm',msg);return self.git('rev-parse','HEAD')
 def gate(self,event='pull_request',base=None,head=None):
  env={**os.environ,'EVENT':event,'PR_BASE':base or self.base,'PUSH_BASE':base or self.base,'HEAD_SHA':head or self.git('rev-parse','HEAD'),'PYTHONPATH':'tests/neutral-template'}
  return subprocess.run(['bash','-c',SCRIPT],cwd=self.p,env=env,capture_output=True,text=True)
 def success(self,r):self.assertEqual(r.returncode,0,r.stdout+r.stderr)
 def refuse(self,r):self.assertNotEqual(r.returncode,0,r.stdout+r.stderr)
 def test_initial(self):self.success(self.gate('push','0'*40))
 def test_docs_change(self):
  (self.p/'README.md').write_text('# Changed\n');self.commit('docs');self.success(self.gate())
 def test_missing_codeowners(self):
  (self.p/'.github/CODEOWNERS').unlink();self.commit('removed');self.refuse(self.gate())
 def test_missing_changelog(self):
  (self.p/'CHANGELOG.md').unlink();self.commit('removed');self.refuse(self.gate())
 def test_untracked_maintainers(self):
  (self.p/'MAINTAINERS.md').unlink();self.commit('removed');(self.p/'MAINTAINERS.md').write_text('# Untracked\n');self.refuse(self.gate())
 def test_symlink_codeowners(self):
  (self.p/'.github/CODEOWNERS').unlink();(self.p/'.github/CODEOWNERS').symlink_to('../README.md');self.commit('link');self.refuse(self.gate())
 def test_wrong_head(self):self.refuse(self.gate(head='1'*40))
 def test_blank_codeowners(self):
  (self.p/'.github/CODEOWNERS').write_text('\n\n');self.commit('blank');self.refuse(self.gate())
 def test_binary_maintainers(self):
  (self.p/'MAINTAINERS.md').write_bytes(b'Fake\x00');self.commit('binary');self.refuse(self.gate())
 def test_invalid_utf8_changelog(self):
  (self.p/'CHANGELOG.md').write_bytes(b'bad\xff');self.commit('invalid');self.refuse(self.gate())
if __name__=='__main__':unittest.main(verbosity=2)
