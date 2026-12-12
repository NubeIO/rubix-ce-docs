#!/usr/bin/env python3
"""
make_reference.py: build the pandoc reference .docx for one page size.

The reference document carries every Word style the guides use, so the
.docx output looks like the PDF: Floconnex teal headings, teal table
header row, shaded callouts, the logo in the page header and a page
number in the footer. Brand values come from the same palette as
floconnex-skin.css (see that file for the colour rationale).

Usage:
    make_reference.py PANDOC_BIN SIZE(a4|a5) LOGO_PNG OUT_DOCX
"""
import subprocess
import sys

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor

PANDOC, SIZE, LOGO, OUT = sys.argv[1:5]

ACCENT = RGBColor(0x2C, 0x7A, 0x84)   # deep Nube teal
INK = RGBColor(0x0B, 0x22, 0x36)
SOFT = RGBColor(0x33, 0x47, 0x5B)
FONT = "Arial"

# Page geometry and type scale per size. A5 is the print deliverable.
GEOMETRY = {
    "a4": dict(w=210, h=297, margin=20, body=10.5, h1=18, h2=13.5, h3=11.5, title=30, header_logo=32),
    "a5": dict(w=148, h=210, margin=14, body=9, h1=14, h2=11.5, h3=10, title=22, header_logo=26),
}
G = GEOMETRY[SIZE]

CALLOUTS = {
    # style name: (fill, left border)
    "Callout Info": ("E6F2F3", "2C7A84"),
    "Callout Warning": ("FEF3C7", "E0A800"),
    "Callout Danger": ("FDE8EA", "C00000"),
}


def default_reference(path):
    with open(path, "wb") as fh:
        fh.write(subprocess.check_output([PANDOC, "--print-default-data-file", "reference.docx"]))


def set_font(style, size=None, bold=None, color=None):
    font = style.font
    font.name = FONT
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), FONT)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if rfonts.get(qn(attr)) is not None:
            del rfonts.attrib[qn(attr)]
    if size is not None:
        font.size = Pt(size)
    if bold is not None:
        font.bold = bold
    if color is not None:
        font.color.rgb = color


def shade_and_border(ppr, fill, border):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    bdr = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), "24")
    left.set(qn("w:space"), "8")
    left.set(qn("w:color"), border)
    bdr.append(left)
    ppr.append(bdr)
    ppr.append(shd)


def paragraph_style(doc, name, base="Normal"):
    styles = doc.styles
    try:
        return styles[name]
    except KeyError:
        st = styles.add_style(name, 1)  # 1 = paragraph
        st.base_style = styles[base]
        return st


def table_style(doc):
    """Pandoc tags every table with the style "Table": give it borders and a teal header row."""
    st = doc.styles["Table"]
    tblpr = st.element.find(qn("w:tblPr"))
    if tblpr is None:
        tblpr = OxmlElement("w:tblPr")
        st.element.append(tblpr)
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:" + edge)
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), "C9D6D8")
        borders.append(e)
    tblpr.append(borders)
    mar = OxmlElement("w:tblCellMar")
    for edge, w in (("top", 60), ("left", 100), ("bottom", 60), ("right", 100)):
        e = OxmlElement("w:" + edge)
        e.set(qn("w:w"), str(w))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblpr.append(mar)
    first = OxmlElement("w:tblStylePr")
    first.set(qn("w:type"), "firstRow")
    rpr = OxmlElement("w:rPr")
    b = OxmlElement("w:b")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "FFFFFF")
    rpr.append(b)
    rpr.append(color)
    tcpr = OxmlElement("w:tcPr")
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "2C7A84")
    tcpr.append(shd)
    first.append(rpr)
    first.append(tcpr)
    st.element.append(first)


def add_page_field(paragraph):
    run = paragraph.add_run()
    for kind, text in (("begin", None), (None, "PAGE"), ("end", None)):
        if kind:
            fc = OxmlElement("w:fldChar")
            fc.set(qn("w:fldCharType"), kind)
            run._r.append(fc)
        else:
            it = OxmlElement("w:instrText")
            it.set(qn("xml:space"), "preserve")
            it.text = text
            run._r.append(it)


def main():
    default_reference(OUT)
    doc = Document(OUT)

    # Page geometry: pandoc copies the reference's final section properties.
    sec = doc.sections[-1]
    sec.page_width, sec.page_height = Mm(G["w"]), Mm(G["h"])
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Mm(G["margin"]))
    sec.header_distance = sec.footer_distance = Mm(G["margin"] * 0.45)
    sec.different_first_page_header_footer = True  # clean cover page

    # Header: logo, right-aligned. Footer: page number, centred.
    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.add_run().add_picture(LOGO, width=Mm(G["header_logo"]))
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_page_field(fp)

    styles = doc.styles
    for name in ("Normal", "Body Text", "First Paragraph", "Compact"):
        try:
            set_font(styles[name], size=G["body"], color=INK)
        except KeyError:
            pass
    for name, size in (("Heading 1", G["h1"]), ("Heading 2", G["h2"]), ("Heading 3", G["h3"])):
        st = styles[name]
        set_font(st, size=size, bold=True, color=ACCENT)
        st.paragraph_format.space_before = Pt(size * 0.9)
        st.paragraph_format.space_after = Pt(size * 0.35)
        st.paragraph_format.keep_with_next = True
    styles["Heading 1"].paragraph_format.page_break_before = False
    set_font(styles["Title"], size=G["title"], bold=True, color=INK)
    set_font(styles["Subtitle"], size=G["h2"], bold=False, color=SOFT)
    for name in ("Block Text",):
        st = styles[name]
        set_font(st, size=G["body"], color=SOFT)
        ppr = st.element.get_or_add_pPr()
        shade_and_border(ppr, "F2F5F6", "A6A6A6")

    for name, (fill, border) in CALLOUTS.items():
        st = paragraph_style(doc, name)
        set_font(st, size=G["body"], color=INK)
        st.paragraph_format.left_indent = Mm(2)
        st.paragraph_format.space_before = Pt(4)
        st.paragraph_format.space_after = Pt(4)
        shade_and_border(st.element.get_or_add_pPr(), fill, border)

    cover = paragraph_style(doc, "Cover Kicker")
    set_font(cover, size=G["h3"], bold=True, color=ACCENT)
    small = paragraph_style(doc, "Back Page")
    set_font(small, size=G["body"] - 1.5, color=SOFT)

    table_style(doc)
    doc.save(OUT)


if __name__ == "__main__":
    main()
