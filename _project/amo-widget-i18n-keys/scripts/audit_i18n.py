import re
import sys
import pathlib
from collections import Counter

path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "platform/script.js")
text = path.read_text(encoding="utf-8")
used = set(re.findall(r"\bt\(['\"]([a-z0-9_]+)['\"]\)", text))
defined = Counter(re.findall(r"(?<![\w.])([a-z][a-z0-9_]*): ['\"]", text))
missing = sorted(k for k in used if defined[k] == 0)
partial = sorted(k for k in used if 0 < defined[k] < 3)
print("missing:", missing)
print("partial:", partial)
