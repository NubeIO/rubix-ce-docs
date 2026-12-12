#!/usr/bin/env python3
"""
annotate.py: draw numbered callouts on the guide pictures.

Style (same as the Remote Support manual of the tester kit): a red disc with
a white ring and a white number, placed next to the control it names. Each
figure's legend ("1 = ..., 2 = ...") is written in the guide, under the
picture. The untouched original stays in img/orig/; the annotated copy is
written to img/fig/. Re-run after a new screenshot: only figures.toml holds
positions.

figures.toml:
    [[figure]]
    src   = "lcd/fx-home.png"          # under img/orig/
    out   = "inst-04-home.png"         # under img/fig/
    marks = [[x, y, 1], [x, y, 2]]     # centre of each disc, in source pixels
    masks = [[x1, y1, x2, y2]]         # optional: boxes hidden with dots (a password on screen)
    blanks = [[x1, y1, x2, y2]]        # optional: boxes filled with the background (a test-build word)
    crop  = [x1, y1, x2, y2]           # optional: keep only this box (after the marks)

Usage:
    annotate.py IMG_DIR                 # build every figure
    annotate.py IMG_DIR --grid SRC OUT  # write SRC with a 50 px coordinate grid, to place marks
"""
import sys
import tomllib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RED = (200, 16, 30)
WHITE = (255, 255, 255)
FONT_PATHS = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def font(size):
    for p in FONT_PATHS:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def disc_radius(img):
    """Disc size follows the picture's width, so a panel shot (1024 px) and a
    phone shot (786 px wide but tall) print at a similar size."""
    w, h = img.size
    phone = h > w
    return max(13, round(w * (0.034 if phone else 0.016)))


def draw_masks(img, masks):
    """Hide a secret (a password on screen): fill the box with the page colour and draw dots."""
    d = ImageDraw.Draw(img)
    for x1, y1, x2, y2 in masks:
        bg = img.getpixel((x1 - 2, y1 - 2))
        d.rectangle([x1, y1, x2, y2], fill=bg)
        r = max(3, (y2 - y1) // 5)
        cy = (y1 + y2) // 2
        for i in range(8):
            cx = x1 + r + i * r * 3
            if cx + r > x2:
                break
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(11, 34, 54))
    return img


def draw_marks(img, marks):
    img = img.convert("RGB")
    d = ImageDraw.Draw(img)
    r = disc_radius(img)
    f = font(round(r * 1.15))
    for x, y, n in marks:
        d.ellipse([x - r - 3, y - r - 3, x + r + 3, y + r + 3], fill=WHITE)
        d.ellipse([x - r, y - r, x + r, y + r], fill=RED)
        d.text((x, y), str(n), fill=WHITE, font=f, anchor="mm")
    return img


def grid(src, out):
    img = Image.open(src).convert("RGB")
    d = ImageDraw.Draw(img)
    f = font(12)
    step = 50
    for x in range(0, img.width, step):
        d.line([(x, 0), (x, img.height)], fill=(255, 0, 255) if x % 100 == 0 else (255, 180, 255), width=1)
        if x % 100 == 0:
            d.text((x + 2, 2), str(x), fill=(200, 0, 200), font=f)
    for y in range(0, img.height, step):
        d.line([(0, y), (img.width, y)], fill=(255, 0, 255) if y % 100 == 0 else (255, 180, 255), width=1)
        if y % 100 == 0:
            d.text((2, y + 2), str(y), fill=(200, 0, 200), font=f)
    img.save(out)


def main():
    img_dir = Path(sys.argv[1])
    if len(sys.argv) > 2 and sys.argv[2] == "--grid":
        grid(sys.argv[3], sys.argv[4])
        return
    spec = tomllib.load(open(Path(__file__).with_name("figures.toml"), "rb"))
    (img_dir / "fig").mkdir(exist_ok=True)
    for fig in spec["figure"]:
        src = img_dir / "orig" / fig["src"]
        out = img_dir / "fig" / fig["out"]
        img = draw_masks(Image.open(src).convert("RGB"), fig.get("masks", []))
        for x1, y1, x2, y2 in fig.get("blanks", []):   # remove a word (a test-build label) without leaving dots
            ImageDraw.Draw(img).rectangle([x1, y1, x2, y2], fill=img.getpixel((x1 - 2, y1 - 2)))
        img = draw_marks(img, fig.get("marks", []))
        if "crop" in fig:   # e.g. drop a phone's status bar; marks are placed in source pixels, before the crop
            img = img.crop(tuple(fig["crop"]))
        img.save(out, optimize=True)
        print("  ", out.name, len(fig.get("marks", [])), "marks")


if __name__ == "__main__":
    main()
