#!/usr/bin/env python3
"""
number_figures.py: give the figures of a guide their numbers.

The guide source names its figures: a caption starts "*Figure @name:" and a
reference says "Figure @name". Numbers follow the order of the captions, so
moving or adding a picture never leaves a wrong cross-reference. Every
reference must have a caption, and every name may have one caption only.

Usage:
    number_figures.py SOURCE.md OUT.md
"""
import re
import sys

src, out = sys.argv[1], sys.argv[2]
text = open(src, encoding="utf-8").read()
names = re.findall(r"\*Figure @([a-z0-9-]+):", text)
dupes = {n for n in names if names.count(n) > 1}
if dupes:
    sys.exit("duplicate captions: %s" % ", ".join(sorted(dupes)))
number = {n: str(i + 1) for i, n in enumerate(names)}
missing = sorted(set(re.findall(r"Figure @([a-z0-9-]+)", text)) - set(number))
if missing:
    sys.exit("references without a caption: %s" % ", ".join(missing))
text = re.sub(r"Figure @([a-z0-9-]+)", lambda m: "Figure " + number[m.group(1)], text)
open(out, "w", encoding="utf-8").write(text)
print("%s: %d figures" % (out, len(names)))
