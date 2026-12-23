"""Check a proposed commit message or all non-merge commits in a range."""
import argparse
from pathlib import Path
import re
import subprocess
import sys


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def check(title, label):
    if (not re.fullmatch(r"(feat|fix|docs|refactor|chore)\((writing|specs|workflows|docs|readme|agents|tools)\): \S.*", title)
            or not re.search(r"[一-鿿]", title)
            or title.endswith(("。", ".", "．"))):
        sys.exit(f"{label} 的标题不符合 specs/commit.md，示例为 fix(specs): 修正授权范围")


def audit(base, head):
    for sha in git("rev-list", "--reverse", "--no-merges", f"{base}..{head}").splitlines():
        check(git("show", "-s", "--format=%s", sha), sha)
        subprocess.run(["git", "show", "--check", "--format=%H", sha], check=True,
                       stdout=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--message", type=Path)
    mode.add_argument("--range", nargs=2, metavar=("BASE", "HEAD"))
    mode.add_argument("--title")
    args = parser.parse_args()
    if args.message:
        title = subprocess.check_output(["git", "stripspace", "--strip-comments"],
                                        input=args.message.read_text(), text=True).partition("\n")[0]
        if not (Path(git("rev-parse", "--git-path", "MERGE_HEAD")).exists()
                and title.startswith("Merge ")):
            check(title, "提交")
    elif args.title is not None:
        check(args.title, "PR")
    else:
        audit(*args.range)
