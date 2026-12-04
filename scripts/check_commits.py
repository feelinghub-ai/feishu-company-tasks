"""Check the PR title and every commit introduced by the PR."""

import os
import re
import subprocess
import sys


HEADER = (
    r"(?:feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)"
    r"(?:\([a-z0-9][a-z0-9._/-]*\))?!?: [A-Za-z][ -~]*"
)
MESSAGE = re.compile(rf"{HEADER}(?:\n[\t -~]*)*")


def git(*args):
    return subprocess.check_output(["git", *args], text=True, encoding="utf-8", errors="replace")


def main():
    if sys.argv[1:] == ["--ruleset-pattern"]:
        print(rf"\A{MESSAGE.pattern}\z")
        return 0

    base, head = sys.argv[1:]
    if not all(re.fullmatch(r"[a-f0-9]{40}", sha) for sha in (base, head)):
        raise SystemExit("Expected full Git SHAs for the PR base and head.")

    messages = [("PR title", os.environ["PR_TITLE"], re.compile(HEADER))]
    for sha in git("rev-list", "--reverse", f"{base}..{head}").splitlines():
        messages.append((f"Commit {sha[:12]}", git("show", "-s", "--format=%B", sha), MESSAGE))

    failed = [label for label, message, pattern in messages if not pattern.fullmatch(message)]
    for label in failed:
        print(f"{label}: use an English Conventional Commit, e.g. 'fix(cli): handle missing role'.")
    return bool(failed)


if __name__ == "__main__":
    sys.exit(main())
