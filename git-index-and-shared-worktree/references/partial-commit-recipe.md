# Partial commit recipe for a shared worktree

1. `git show HEAD:<file>` gives the HEAD version (not the working copy).
2. Insert your block at a unique anchor line; write the result to a scratch file.
3. `git hash-object -w --stdin` returns the blob hash.
4. `git ls-files -s <file>` gives the current mode (usually 100644).
5. `git update-index --cacheinfo <mode>,<hash>,<file>` stages only that blob.
6. `git diff --cached --stat` must list just your change. Then commit.
7. Re-check `git diff <file>`: the other session's hunks stay unstaged and intact.

Avoid `git add -p` (interactive) and `git add <file>` (sweeps in others' hunks).
