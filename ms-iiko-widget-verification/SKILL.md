---
name: ms-iiko-widget-verification
description: Use when testing or committing the ms_iiko widget repo.
category: amocrm-widget
---

# ms_iiko verification

Run the suite with `python3 -m unittest discover tests`. pytest is not installed here, and the README names unittest.

`tests/test_web.py` needs `dist/widget.zip`. Run `python3 build.py` first. Without it, `test_private_archive_and_logo_public` fails with a 404 on `/private.zip`. build.py creates `dist/` from nothing, so if `dist/` was absent before your run, remove it before committing.

Split the run into the four modules (`tests.test_core`, `test_demo`, `test_shop`, `test_web`) in parallel, each under `timeout 110`. The full suite took about 40 seconds.

Before blaming your change, run the same module on a clean export of master: `git archive origin/master | tar -x -C <new empty dir>`. A failure on both is pre-existing; report it that way.

Commit fixes on a local branch. Do not push or open a PR until the owner says yes.

For widget behaviour (cart, quantities, keys), see the iiko-order-widget-rules skill.
