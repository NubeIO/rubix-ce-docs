#!/usr/bin/env python3
"""
fit_tables.py DOCX: fit every table to the page's text width (after pandoc).

pandoc writes each table's grid for a fixed width; on A5 (120 mm of text) that grid was 140 mm, so Word drew every
table past the right margin. This scales the grid columns and the cells to the text width, keeping their ratios,
and sets the table to 100 % of the width with a fixed layout (Word then wraps the text inside the cells).
"""
import sys

import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def fit(path):
    d = docx.Document(path)
    s = d.sections[0]
    text_tw = int((s.page_width - s.left_margin - s.right_margin) / 635)   # EMU -> twips
    for t in d.tables:
        tbl = t._tbl
        cols = tbl.tblGrid.findall(qn("w:gridCol"))
        widths = [int(c.get(qn("w:w")) or 0) for c in cols]
        total = sum(widths) or 1
        new = [max(300, round(w * text_tw / total)) for w in widths]
        for c, w in zip(cols, new):
            c.set(qn("w:w"), str(w))
        pr = tbl.tblPr
        tw = pr.find(qn("w:tblW"))
        if tw is None:
            tw = OxmlElement("w:tblW")
            pr.append(tw)
        tw.set(qn("w:type"), "pct")
        tw.set(qn("w:w"), "5000")
        lay = pr.find(qn("w:tblLayout"))
        if lay is None:
            lay = OxmlElement("w:tblLayout")
            pr.append(lay)
        lay.set(qn("w:type"), "fixed")
        for row in tbl.findall(qn("w:tr")):
            for i, tc in enumerate(row.findall(qn("w:tc"))):
                tcpr = tc.find(qn("w:tcPr"))
                if tcpr is None:
                    continue
                tcw = tcpr.find(qn("w:tcW"))
                if tcw is not None and i < len(new):
                    tcw.set(qn("w:type"), "dxa")
                    tcw.set(qn("w:w"), str(new[i]))
    d.save(path)


if __name__ == "__main__":
    for p in sys.argv[1:]:
        fit(p)
