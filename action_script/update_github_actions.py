#!/usr/bin/env python3
"""Update the versions of the GitHub Actions used in .github/workflows.

For every `uses: owner/repo@vX[.Y[.Z]]` it looks up the latest release of the
action (via the `gh` CLI) and bumps the reference, keeping the same precision
as the current one (`@v8` stays a major-only tag, `@v5.0.1` stays a full tag).
Branch refs (e.g. `@master`), commit SHAs, local and docker actions are skipped.

Usage: python action_script/update_github_actions.py [--dry-run]
"""

import json
import re
import subprocess
import sys
from functools import cache
from pathlib import Path

WORKFLOWS_DIR = Path(__file__).resolve().parent.parent / ".github" / "workflows"
USES_RE = re.compile(r"(?P<prefix>uses:\s*['\"]?)(?P<action>[\w.-]+/[\w.-]+(?:/[\w./-]+)?)@(?P<ref>v?\d+(?:\.\d+)*)")
VERSION_RE = re.compile(r"^v?(\d+(?:\.\d+)*)$")


def gh_api(path: str):
    result = subprocess.run(["gh", "api", path], capture_output=True, text=True, check=False)
    if result.returncode != 0:
        return None
    return json.loads(result.stdout)


def parse(tag: str) -> tuple[int, ...] | None:
    match = VERSION_RE.match(tag)
    return tuple(int(p) for p in match.group(1).split(".")) if match else None


@cache
def latest_version(repo: str) -> str | None:
    release = gh_api(f"repos/{repo}/releases/latest")
    if release and parse(release.get("tag_name", "")):
        return release["tag_name"]
    tags = gh_api(f"repos/{repo}/tags?per_page=100") or []
    versions = [t["name"] for t in tags if parse(t["name"])]
    return max(versions, key=parse, default=None)


@cache
def tag_exists(repo: str, tag: str) -> bool:
    return gh_api(f"repos/{repo}/git/ref/tags/{tag}") is not None


def new_ref(action: str, current: str) -> str | None:
    repo = "/".join(action.split("/")[:2])
    latest = latest_version(repo)
    if latest is None:
        print(f"  ! {action}: no release found", file=sys.stderr)
        return None
    current_v, latest_v = parse(current), parse(latest)
    truncated = latest_v[: len(current_v)]
    if truncated <= current_v:
        return None
    prefix = "v" if current.startswith("v") else ""
    candidate = prefix + ".".join(str(p) for p in truncated)
    if candidate != latest and not tag_exists(repo, candidate):
        candidate = latest
    return candidate


def main() -> int:
    dry_run = "--dry-run" in sys.argv
    if subprocess.run(["gh", "--version"], capture_output=True).returncode != 0:
        print("gh CLI not available: skipping GitHub Actions update", file=sys.stderr)
        return 1

    changed = 0
    for workflow in sorted(WORKFLOWS_DIR.glob("*.y*ml")):
        text = workflow.read_text()

        def replace(match: re.Match) -> str:
            nonlocal changed
            action, ref = match.group("action"), match.group("ref")
            updated = new_ref(action, ref)
            if updated is None:
                return match.group(0)
            changed += 1
            print(f"  {workflow.name}: {action} {ref} -> {updated}")
            return f"{match.group('prefix')}{action}@{updated}"

        new_text = USES_RE.sub(replace, text)
        if new_text != text and not dry_run:
            workflow.write_text(new_text)

    print(f"GitHub Actions: {changed} reference(s) {'to update' if dry_run else 'updated'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
