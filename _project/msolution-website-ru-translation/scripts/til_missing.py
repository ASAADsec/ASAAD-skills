"""List UI strings in the hub and sotuv pages that have no RU entry in js/til/ru-*.json.

Usage: python -I til_missing.py <project_root>
"""
import json
import re
import sys
from pathlib import Path

SECTIONS = ("umumiy", "boshqa", "sotuv", "realizator")
SOURCES = (
    "api/sotuv/src/actions/hub.php",
    "hub/index.php",
    "api/sotuv/src/page/hub.js",
)
SKIP_PREFIXES = ("/", "#", "<", ".", "[", "Location", "Content", "Cache",
                 "application", "text/", "SV_", "sv_")


def load_dictionary(base):
    table = {}
    for name in SECTIONS:
        path = base / "js" / "til" / ("ru-%s.json" % name)
        if path.exists():
            table.update(json.loads(path.read_text(encoding="utf-8"))["T"])
    return table


def candidate_strings(base):
    found = set()
    for rel in SOURCES:
        text = (base / rel).read_text(encoding="utf-8")
        # PHP single-quoted strings, with backslash-quote escapes
        for m in re.finditer(r"'((?:[^'\\\n]|\\.)*)'", text):
            found.add(m.group(1).replace("\\'", "'"))
        # text nodes in the page template
        for m in re.finditer(r">([^<>\n]+)<", text):
            found.add(m.group(1).strip())
        # double-quoted strings in the JS
        found.update(re.findall(r'"([^"\n]+)"', text))
    return found


def main(root):
    base = Path(root)
    table = load_dictionary(base)
    for s in sorted(candidate_strings(base)):
        s = s.strip()
        if not s or s in table or not re.search(r"[A-Za-z]{3}", s):
            continue
        if s.startswith(SKIP_PREFIXES) or re.fullmatch(r"[a-z_]+", s):
            continue
        print(s)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1])
