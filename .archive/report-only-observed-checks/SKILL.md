---
name: report-only-observed-checks
description: Use when writing a final report on checks run.
category: verification
---

# Report only the checks whose output you saw pass

A final report states a check as done only when its output was on screen and passed.

- A command that printed an error did not run. A `SyntaxError`, `unterminated string`, or a missing output line is a failed check, not a pass. Fix it and rerun before you report.
- "I tested X live" needs a call that exercised X and its output. Do not write a feature test, a search test or a success message from a source read or an import alone.
- Name the exact check and its result: "pytest 19 passed", "rebuild returned 1930 chunks". Do not summarise an unrun step as if it passed.
- List what you did not check, in one line, so the user knows the gap.
- A check that fails and then passes on a rerun is not a clean pass. Report the failing output, what you changed, and the rerun. Do not label it "random timing" or "flaky" without a reproduction or a logged cause; an unexplained failure stays open.
- A reviewer's findings are not fixes. Say which were fixed and rerun, and which are still open.
