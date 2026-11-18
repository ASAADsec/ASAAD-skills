"""Sparse-clone only the folders that hold SKILL.md from each repo in a list.

Usage: python -I sparse_clone_skill_folders.py repos.txt DEST_DIR
repos.txt holds one owner/repo per line. Runs no installers and executes no repo code.
"""
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WORKERS = 8
TIMEOUT_S = 240
ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_LFS_SKIP_SMUDGE": "1"}
ROOT_PATTERNS = ["/*", "!/*/", "/references/", "/scripts/", "/templates/", "/assets/"]


def git(*args: str, cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True,
                          timeout=TIMEOUT_S, env=ENV, cwd=cwd)


def skill_dirs(target: Path) -> list[str]:
    files = git("ls-tree", "-r", "--name-only", "HEAD", cwd=target).stdout.splitlines()
    dirs = set()
    for f in files:
        if f != "SKILL.md" and not f.endswith("/SKILL.md"):
            continue
        if "node_modules/" in f:
            continue
        dirs.add(f.rsplit("/", 1)[0] if "/" in f else "")
    return sorted(dirs)


def fetch(repo: str, dest: Path) -> tuple[str, str]:
    target = dest / repo.replace("/", "__")
    if (target / ".git").exists():
        return repo, "exists"
    try:
        proc = subprocess.run(
            ["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout",
             "--no-tags", f"https://github.com/{repo}.git", str(target)],
            capture_output=True, text=True, timeout=TIMEOUT_S, env=ENV)
        if proc.returncode:
            return repo, f"fail: {proc.stderr.strip()[-160:]}"
        dirs = skill_dirs(target)
        if not dirs:
            shutil.rmtree(target, ignore_errors=True)
            return repo, "no_skill"
        patterns = []
        for d in dirs:
            patterns += ROOT_PATTERNS if d == "" else [f"/{d}/"]
        git("sparse-checkout", "set", "--no-cone", *patterns, cwd=target)
        proc = git("checkout", "-q", cwd=target)
        return repo, "ok" if proc.returncode == 0 else f"fail checkout: {proc.stderr.strip()[-160:]}"
    except subprocess.TimeoutExpired:
        return repo, "timeout"


def main() -> None:
    repos = [r.strip() for r in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if r.strip()]
    dest = Path(sys.argv[2])
    dest.mkdir(parents=True, exist_ok=True)
    results = {}
    with ThreadPoolExecutor(WORKERS) as pool:
        for repo, status in pool.map(lambda r: fetch(r, dest), repos):
            results[repo] = status
    (dest.parent / "clone-results.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    ok = sum(1 for v in results.values() if v in ("ok", "exists"))
    print(f"done: {ok}/{len(repos)} ok")


if __name__ == "__main__":
    main()
