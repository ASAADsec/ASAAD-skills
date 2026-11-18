---
name: split-large-module-verified
description: Use when splitting a large module or source file (over 800 lines: Python classes into mixins, or PHP and JS files with global functions into section files loaded by an include list) and proving the split changed nothing.
category: refactoring
---

# Split a large module into mixins, then prove nothing changed

- Move code by source span, never by retyping. For each top-level def or class-body method, take the span from its first decorator or leading comment to `end_lineno` with `ast.get_source_segment`, and write those bytes into the new module. Text stays byte-identical.
- Keep the old import path working. The original module re-exports every moved public name, and the main class inherits the new mixins: `class Service(CardMixin, DocsMixin, HooksMixin, AdminMixin)`.
- Before committing, compare the definitions of the original (`git show HEAD:<path>`) against the new package. Report missing names, extra names and text diffs. All three must be empty; a non-empty list means the split is not finished.
- Class-level monkeypatches in tests (for example `monkeypatch.setattr(Service, "method", ...)`) still work through the MRO. Check any patch aimed at a module-level name, because that name may have moved.
- Run the full test suite and the linter on the whole repo, not only the touched package.
- Fix section comments and docstrings that point at the old file layout. Leave no orphan section headers.
- Do not hand-copy method bodies, and do not rename methods while splitting. Renames go in a separate change.
- For PHP or other include-list code with global functions and no classes: split by section headers. Move each whole section unchanged into a new file with the same guard line, register it in the bootstrap list directly after the original, and compare every function and define against `git show HEAD:<path>` the same way. Run a syntax check (`php -l`) on each file.
- Browser JS split into factory files that share reassigned state (`let me`, `let lang`, `let period`): a plain identifier rename is unsafe. Route the mutable variables through one accessor object (`C.x` getter/setter), rewrite identifiers only outside strings, comments, regex literals and object keys (`{ period: period }` keeps its key), then run `node --check` on every output. Prove equality in a real browser: load the old and new page against the same backend fixture and compare visible text per tab. A run cut short is unverified; report it as such, not as passed.
- Record the regression baseline on HEAD before the split. After the split the set of failing checks must be identical. A pass count alone proves nothing when the suite already has stale expectations.
- Read and write files with `newline=""` so CRLF endings survive. A whole-file diff means the endings changed.
- When `git add -p` cannot be driven non-interactively, write the intended file with `git hash-object -w --stdin` and stage it with `git update-index --cacheinfo`.
