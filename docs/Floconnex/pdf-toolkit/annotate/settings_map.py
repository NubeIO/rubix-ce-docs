#!/usr/bin/env python3
"""
settings_map.py: draw the "Settings map" figure of the Floconnex guides.

A picture instead of an ASCII tree: the Home and Settings screens as small
framed thumbnails joined by an arrow, then two cards that list where each
setting lives ("First screen" and "Swipe up"), with the path in grey after
the item and a coloured tag where it matters. Drawn at 2x for print.

Usage:
    settings_map.py IMG_DIR installer|user OUT_NAME
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = HERE.parent / "assets" / "fonts"
NAVY = (11, 42, 74)
INK = (11, 34, 54)
GREY = (91, 107, 124)
LINE = (205, 214, 224)
CARD = (247, 249, 251)
TAG_BLUE = ((226, 236, 247), NAVY)
TAG_RED = ((253, 232, 234), (176, 32, 44))


def f(weight, size):
    name = {"bold": "Manrope-Bold.ttf", "semi": "Manrope-SemiBold.ttf", "reg": "Manrope-Regular.ttf"}[weight]
    return ImageFont.truetype(str(FONTS / name), size)


# (item, path after it, tag or None)
FIRST = {
    "installer": [
        ("Account", "Link this panel, when it is not linked yet", None),
        ("System configuration", "› Water › All water devices › Add device", None),
        ("", "› Water › Leak protection", None),
        ("", "› Electrical › All electrical devices › Add device", None),
        ("Home", "› About this panel › Check for updates", None),
        ("Notifications · Rates · Display", "", None),
    ],
    "user": [
        ("Account", "your name, this panel, help", None),
        ("System configuration", "your devices and their batteries", None),
        ("Home", "› About this panel › Check for updates", None),
        ("Notifications · Rates · Display", "", None),
    ],
}
SECOND = {
    "installer": [
        ("Time & location", "", None),
        ("Wi-Fi", "network, Change network", None),
        ("Installer access", "QR code for the Floconnex Installer app", ("Installer", TAG_BLUE)),
        ("Factory reset", "", ("Only if support asks", TAG_RED)),
    ],
    "user": [
        ("Time & location", "your home's location", None),
        ("Wi-Fi", "network, Change network", None),
        ("Installer access", "for your installer", ("Installer", TAG_BLUE)),
        ("Factory reset", "", ("Only if support asks", TAG_RED)),
    ],
}


def thumb(path, width):
    img = Image.open(path).convert("RGB")
    img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    bezel, radius = 12, 18
    dev = Image.new("RGBA", (img.width + 2 * bezel, img.height + 2 * bezel), (0, 0, 0, 0))
    ImageDraw.Draw(dev).rounded_rectangle([0, 0, dev.width - 1, dev.height - 1], radius, fill=(28, 31, 36))
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, img.width - 1, img.height - 1], 8, fill=255)
    dev.paste(img, (bezel, bezel), mask)
    return dev


def shadowed(canvas, im, xy, r=18):
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=60)
    sh.paste((0, 0, 0, 255), (xy[0], xy[1] + 10), m)
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    canvas.alpha_composite(im, xy)


def arrow(d, x1, y1, x2, y2, label=None):
    d.line([(x1, y1), (x2 - 18, y2)], fill=NAVY, width=5)
    d.polygon([(x2, y2), (x2 - 22, y2 - 13), (x2 - 22, y2 + 13)], fill=NAVY)
    if label:
        d.text(((x1 + x2) // 2, y1 - 22), label, fill=GREY, font=f("semi", 26), anchor="mb")


def card(canvas, x, y, w, title, rows):
    d = ImageDraw.Draw(canvas)
    row_h, head = 92, 86
    h = head + row_h * len(rows) + 18
    box = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(box).rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=CARD + (255,), outline=LINE + (255,), width=3)
    shadowed(canvas, box, (x, y), 26)
    d.text((x + 36, y + 30), title.upper(), fill=GREY, font=f("bold", 26), anchor="lt")
    ry = y + head
    for i, (item, path, tag) in enumerate(rows):
        if i:
            d.line([(x + 36, ry), (x + w - 36, ry)], fill=LINE, width=2)
        cx = x + 36
        cy = ry + row_h // 2
        if item:
            d.text((cx, cy), item, fill=INK, font=f("bold", 34), anchor="lm")
            cx += d.textlength(item, font=f("bold", 34)) + 18
        else:
            cx += 40   # a continuation row: indented under the item above
        if path:
            d.text((cx, cy + 1), path, fill=GREY, font=f("reg", 29), anchor="lm")
            cx += d.textlength(path, font=f("reg", 29)) + 18
        if tag:
            text, (bg, fg) = tag
            tw = d.textlength(text, font=f("bold", 24))
            tx = x + w - 36 - tw - 32
            d.rounded_rectangle([tx, cy - 22, tx + tw + 32, cy + 22], 22, fill=bg)
            d.text((tx + 16, cy + 1), text, fill=fg, font=f("bold", 24), anchor="lm")
        ry += row_h
    return h


def main():
    img_dir, kind, out = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    first, second = FIRST[kind], SECOND[kind]
    card_w = 1400
    h1 = 86 + 92 * len(first) + 18
    h2 = 86 + 92 * len(second) + 18
    H = 80 + h1 + 60 + h2 + 80
    thumb_w, gap = 400, 210
    home = thumb(img_dir / "orig" / "lcd" / "P07-home-sample.png", thumb_w)
    sett = thumb(img_dir / "orig" / "lcd" / "P08-settings-linked-sample.png", thumb_w)
    hx = 60
    sx = hx + home.width + gap
    bx = sx + sett.width + 70           # the vertical branch line
    cx = bx + 110                       # the cards
    W = cx + card_w + 60
    canvas = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    d = ImageDraw.Draw(canvas)
    ty = (H - home.height) // 2 - 20
    mid = ty + home.height // 2
    y1 = 80
    y2 = y1 + h1 + 60
    # connectors first, so the cards and the thumbnails sit on top of them
    d.line([(sx + sett.width, mid), (bx, mid)], fill=NAVY, width=5)
    d.line([(bx, y1 + h1 // 2), (bx, y2 + h2 // 2)], fill=NAVY, width=5)
    for cy in (y1 + h1 // 2, y2 + h2 // 2):
        d.line([(bx, cy), (cx - 22, cy)], fill=NAVY, width=5)
        d.polygon([(cx - 4, cy), (cx - 26, cy - 13), (cx - 26, cy + 13)], fill=NAVY)
    for x, im, name, sub in ((hx, home, "Home", "start here"), (sx, sett, "Settings", "swipe up for more")):
        d.text((x + im.width // 2, ty - 26), name, fill=INK, font=f("bold", 40), anchor="mb")
        shadowed(canvas, im, (x, ty))
        d.text((x + im.width // 2, ty + im.height + 26), sub, fill=GREY, font=f("semi", 26), anchor="mt")
    d = ImageDraw.Draw(canvas)
    d.line([(hx + home.width + 24, mid), (sx - 40, mid)], fill=NAVY, width=5)
    d.polygon([(sx - 18, mid), (sx - 40, mid - 13), (sx - 40, mid + 13)], fill=NAVY)
    d.text(((hx + home.width + sx) // 2, mid + 22), "tap the gear", fill=GREY, font=f("semi", 24), anchor="mt")
    card(canvas, cx, y1, card_w, "First screen", first)
    card(canvas, cx, y2, card_w, "Swipe up", second)

    (img_dir / "fig").mkdir(exist_ok=True)
    canvas.convert("RGB").save(img_dir / "fig" / out, optimize=True)
    print("  ", out, canvas.size)


if __name__ == "__main__":
    main()
