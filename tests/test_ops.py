import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
sys.dont_write_bytecode = True
import release


class Repository(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(temp.name)
        self.git('init', '-q', '-b', 'main')
        self.git('config', 'user.name', 'Test')
        self.git('config', 'user.email', 'test@example.org')
        self.git('config', 'commit.gpgsign', 'false')
        self.git('config', 'core.hooksPath', '.githooks')
        shutil.copytree(ROOT / '.githooks', '.githooks')
        shutil.copytree(ROOT / 'scripts', 'scripts')
        self.git('add', '.')
        self.git('commit', '-qm', 'chore(tools): 初始化仓库')
        self.base = self.git('rev-parse', 'HEAD')
        baseline = patch.object(release, 'AUDIT_BASE', self.base)
        baseline.start()
        self.addCleanup(baseline.stop)

    def git(self, *args, reject=False):
        proc = subprocess.run(['git', *args], capture_output=True, text=True)
        self.assertEqual(proc.returncode == 0, not reject, proc.stderr)
        return proc.stdout.strip()

    def commit(self, title='feat(specs): 新增规范'):
        self.git('commit', '--allow-empty', '-qm', title)
        return self.git('rev-parse', 'HEAD')

    def test_hooks(self):
        Path('notes').write_text('bad  \n')
        self.git('add', 'notes')
        Path('notes').write_text('clean\n')
        self.git('commit', '-qm', 'docs(docs): 新增说明', reject=True)
        self.git('add', 'notes')
        for title in ['bad', 'docs(other): 新增说明', 'docs(docs): English', 'fix(specs): 修改。']:
            self.git('commit', '-qm', title, reject=True)
        self.commit('docs(docs): 新增说明')

    def test_range(self):
        self.git('commit', '--allow-empty', '--no-verify', '-qm', 'bad')
        with self.assertRaises(SystemExit):
            release.audit(self.base, self.commit())

    def test_first_release(self):
        self.git('commit', '--allow-empty', '--no-verify', '-qm', 'legacy')
        with patch.object(release, 'AUDIT_BASE', self.git('rev-parse', 'HEAD')):
            notes = release.prepare('v0.1.0', self.commit(), {})
            self.assertNotIn('legacy', notes)
            self.assertIn('新增规范', notes)
            self.git('commit', '--allow-empty', '--no-verify', '-qm', 'bad')
            with self.assertRaises(SystemExit):
                release.prepare('v0.1.0', self.git('rev-parse', 'HEAD'), {})

    def test_versions(self):
        for bad in ['0.1.0', 'v1.01.0', 'v0.2.0-rc.0']:
            with self.assertRaises(SystemExit):
                release.version(bad)
        head = self.commit()
        tags = {'v0.1.0-rc.1': head}
        self.assertIn('新增规范', release.prepare('v0.1.0', head, tags))
        for bad in ['v0.1.0-beta.2', 'v0.1.0-rc.1']:
            with self.assertRaises(SystemExit):
                release.prepare(bad, self.commit(), tags)

    def test_publish(self):
        head = self.commit()
        tag = 'v0.1.0-beta.1'
        with patch.object(sys, 'argv', ['release.py', tag, '--publish', head]), \
                patch.object(release, 'remote_tags', side_effect=[{}, {tag: head}]), \
                patch.object(release, 'prepare', return_value='notes'), \
                patch.object(release, 'git', side_effect=[head, '', 'false']), \
                patch.object(subprocess, 'run') as run, \
                patch.object(subprocess, 'check_output', return_value='{"isDraft":false,"isPrerelease":true,"tagName":"v0.1.0-beta.1","url":"test"}'):
            release.main()
            self.assertEqual(run.call_args_list[1].args[0], ['git', 'push', 'origin', head + ':refs/tags/' + tag])
            self.assertIn('--verify-tag', run.call_args.args[0])
            self.assertIn('--prerelease', run.call_args.args[0])

    def test_resume_after_tag_push(self):
        head = self.commit()
        tag = 'v0.1.0'
        with tempfile.TemporaryDirectory() as remote, tempfile.TemporaryDirectory() as bin_dir:
            self.git('init', '--bare', '-q', remote)
            self.git('remote', 'add', 'origin', remote)
            self.git('push', 'origin', 'main')
            gh = Path(bin_dir) / 'gh'
            gh.write_text('''#!/bin/sh
case "$1 $2" in
  'auth status') exit 0 ;;
  'release create') exit "${CREATE_STATUS:-0}" ;;
  'release view') echo '{"tagName":"v0.1.0","isDraft":false,"isPrerelease":false,"url":"test"}' ;;
  *) exit 1 ;;
esac
''')
            gh.chmod(0o755)
            real_git = release.git

            def local_git(*args):
                if args[:2] == ('remote', 'get-url'):
                    return 'https://github.com/jwu/jstack.git'
                return real_git(*args)

            with patch.object(release, 'git', local_git), \
                    patch.object(sys, 'argv', ['release.py', tag, '--publish', head]), \
                    patch.dict(os.environ, PATH=bin_dir + os.pathsep + os.environ['PATH'], CREATE_STATUS='1'):
                with self.assertRaises(subprocess.CalledProcessError):
                    release.main()
                self.assertEqual(release.remote_tags(head), {tag: head})
                os.environ['CREATE_STATUS'] = '0'
                release.main()
                self.assertEqual(release.remote_tags(head), {tag: head})

    def test_wrong_sha(self):
        self.commit()
        with patch.object(sys, 'argv', ['release.py', 'v0.1.0', '--publish', self.base]), \
                patch.object(release, 'remote_tags') as remote, self.assertRaises(SystemExit):
            release.main()
        remote.assert_not_called()
