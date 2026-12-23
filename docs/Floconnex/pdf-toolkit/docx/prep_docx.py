#!/usr/bin/env python3
"""
prep_docx.py: turn a guide's website Markdown into pandoc Markdown for .docx.

The guides are written for Docusaurus (raw HTML callouts, JSX images, a size
hack in image alt text). Word ignores raw HTML, so this pass rewrites those
into pandoc constructs that map onto the styles in the reference .docx:

  <div class="callout-info|warning|danger">  ->  ::: {custom-style="Callout Info|..."}
  <img src={require("./x.png").default} .../> ->  ![](x.png){width=<phone>}   (phone screenshots)
  ![max800px](x.png)                          ->  ![](x.png){width=100%}
  front matter + the H1 title                 ->  a cover page built from project.toml
  [back_page] in project.toml                 ->  a closing page

Usage:
    prep_docx.py GUIDE_MD PROJECT_TOML SIZE(a4|a5) LOGO_PNG COVER_PNG OUT_MD
"""
import html
import re
import sys
import tomllib
from pathlib import Path

GUIDE, MANIFEST, SIZE, LOGO, COVER, OUT = sys.argv[1:7]
PHONE_WIDTH = {"a4": "60mm", "a5": "46mm"}[SIZE]
PAGE_BREAK = '```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```'

CALLOUT_STYLE = {"info": "Callout Info", "warning": "Callout Warning", "danger": "Callout Danger"}


def plain(s):
    """Manifest strings may carry HTML (<br>, &amp;): flatten them for Word."""
    return html.unescape(re.sub(r"<br\s*/?>", " ", s))


def guide_entry(manifest, md_path):
    name = Path(md_path).name
    for g in manifest["guides"]:
        if Path(g["file"]).name == name:
            return g
    raise SystemExit(f"error: {name} is not listed in [[guides]] of project.toml")


def convert(body):
    body = re.sub(r"\A---\n.*?\n---\n", "", body, flags=re.S)           # front matter
    body = re.sub(r"\A\s*# [^\n]*\n", "", body, count=1)                 # H1 title -> cover
    body = re.sub(r'<div class="callout-(info|warning|danger)(?: tip)?">',
                  lambda m: '::: {custom-style="%s"}' % CALLOUT_STYLE[m.group(1)], body)
    body = re.sub(r'<div class="glance">', "::: glance", body)          # its </div> below needs an opener too
    body = re.sub(r"^</div>\s*$", ":::", body, flags=re.M)
    body = re.sub(r'<img src=\{require\("\./([^"]+)"\)\.default\}[^>]*/>',
                  lambda m: "![](%s){width=%s}" % (m.group(1), PHONE_WIDTH), body)
    body = re.sub(r"!\[max\d+px\]\(([^)]+)\)", r"![](\1){width=100%}", body)
    return body


def cover(g):
    return "\n\n".join([
        "![](%s){width=45%%}" % LOGO,
        '::: {custom-style="Title"}\n%s\n:::' % plain(g["title"]),
        '::: {custom-style="Cover Kicker"}\n%s\n:::' % plain(g.get("cover_sub", "")),
        '::: {custom-style="Subtitle"}\n%s\n:::' % plain(g.get("subtitle", "")),
        "![](%s){width=100%%}" % COVER,
        PAGE_BREAK,
    ])


def back_page(m):
    bp = m["back_page"]
    lines = ["**%s**" % plain(bp["heading"])]
    lines += [plain(t) for t in bp["trademarks"]]
    lines.append(plain(bp["company"]))
    lines += ["[%s](%s)" % (plain(l["text"]), l["href"]) for l in bp.get("links", [])]
    lines.append(plain(bp["contact"]))
    return PAGE_BREAK + "\n\n" + '::: {custom-style="Back Page"}\n' + "\n\n".join(lines) + "\n:::\n"


def main():
    manifest = tomllib.load(open(MANIFEST, "rb"))
    g = guide_entry(manifest, GUIDE)
    body = convert(Path(GUIDE).read_text(encoding="utf-8"))
    Path(OUT).write_text(cover(g) + "\n\n" + body.strip() + "\n\n" + back_page(manifest), encoding="utf-8")


if __name__ == "__main__":
    main()
