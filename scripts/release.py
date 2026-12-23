"""Prepare notes locally. Publish only an explicitly selected origin/main commit."""
import argparse
import json
import re
import subprocess
import sys

sys.dont_write_bytecode = True
from check_commit import audit, git

REPO = 'jwu/jstack'
# Last main commit before jstack adopted the commit audit.
AUDIT_BASE = '047f1576cf1c26987c00aa5316277a9563de75f4'
VERSION = re.compile(r'v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-(alpha|beta|rc)\.([1-9][0-9]*))?')


def version(tag):
    m = VERSION.fullmatch(tag)
    if not m:
        sys.exit(f'版本格式不符 {tag}，示例为 v0.1.0 或 v0.1.0-rc.1')
    return (*map(int, m.group(1, 2, 3)), ('alpha', 'beta', 'rc', None).index(m[4]), int(m[5] or 0))


def prepare(tag, sha, tags):
    target = version(tag)
    if tag in tags and tags[tag] != sha:
        sys.exit('已有同名标签指向其他提交，停止发布')
    previous = max((t for t in tags if t != tag and VERSION.fullmatch(t)), key=version, default=None)
    if previous and target <= version(previous):
        sys.exit('版本必须高于已有版本')
    # A stable release includes changes across all prereleases in its series.
    if target[3] == 3:
        previous = max((t for t in tags if t != tag and VERSION.fullmatch(t) and version(t)[3] == 3),
                       key=version, default=None)
    base = tags[previous] if previous else AUDIT_BASE
    subprocess.run(['git', 'merge-base', '--is-ancestor', base, sha], check=True)
    audit(base, sha)
    subprocess.run(['git', 'diff', '--check', base, sha], check=True)
    changes = git('log', '--reverse', '--no-merges', '--format=- %s (%h)', f'{base}..{sha}')
    if not changes:
        sys.exit('没有可发布的变更')
    return f'## {tag}\n\n发布提交 `{sha}`\n\n{changes}\n'


def remote_tags(sha):
    if (git('remote', 'get-url', 'origin') != git('remote', 'get-url', '--push', '--all', 'origin')
            or git('remote', 'get-url', 'origin') not in {
        f'https://github.com/{REPO}.git', f'https://github.com/{REPO}', f'git@github.com:{REPO}.git'}):
        sys.exit('origin 推送地址与目标仓库不符')
    refs = {ref: oid for oid, ref in (line.split() for line in
            git('ls-remote', 'origin', 'refs/heads/main', 'refs/tags/v*').splitlines())}
    if refs.get('refs/heads/main') != sha:
        sys.exit('远端 main 与授权版本不符')
    return {ref[10:]: refs.get(ref + '^{}', oid) for ref, oid in refs.items()
            if ref.startswith('refs/tags/') and not ref.endswith('^{}')}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tag')
    parser.add_argument('--publish', metavar='FULL_SHA')
    args = parser.parse_args()
    tag, sha = args.tag, git('rev-parse', 'HEAD')
    version(tag)
    if args.publish is None:
        tags = {t: git('rev-parse', t + '^{commit}') for t in git('tag', '-l', 'v*').splitlines()}
        print(prepare(tag, sha, tags), end='')
        return
    if args.publish != sha or git('status', '--porcelain') or git('rev-parse', '--is-shallow-repository') != 'false':
        sys.exit('发布需要完整历史、干净的工作区和与 HEAD 一致的完整 SHA')
    tags = remote_tags(sha)
    notes = prepare(tag, sha, tags)
    subprocess.run(['gh', 'auth', 'status', '--hostname', 'github.com'], check=True)
    if tag not in tags:
        subprocess.run(['git', 'push', 'origin', f'{sha}:refs/tags/{tag}'], check=True)
    if remote_tags(sha).get(tag) != sha:
        sys.exit('发布标签核对失败')
    cmd = ['gh', 'release', 'create', tag, '--repo', REPO, '--verify-tag', '--title', tag, '--notes-file', '-']
    if '-' in tag:
        cmd.append('--prerelease')
    subprocess.run(cmd, input=notes, text=True, check=True)
    result = json.loads(subprocess.check_output(['gh', 'release', 'view', tag, '--repo', REPO,
                                                '--json', 'tagName,isDraft,isPrerelease,url']))
    if result['isDraft'] or result['tagName'] != tag or result['isPrerelease'] != ('-' in tag):
        sys.exit('Release 状态与预期不符')
    print(result['url'])


if __name__ == '__main__':
    main()
