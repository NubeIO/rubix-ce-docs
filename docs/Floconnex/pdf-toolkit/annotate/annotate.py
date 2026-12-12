#!/usr/bin/env python3
"""
annotate.py: turn a raw screenshot into a guide figure.

Order of work for each figure in figures.toml:
  1. hide private data: `blurs` (QR codes, Panel IDs, LAN addresses), `masks`
     (a password shown as dots), `blanks` (a test-build word, filled with the
     background);
  2. numbered callouts: `marks`, each [x, y, n] or [x, y, n, tx, ty]; with a
     target the disc gets a thin leader line to (tx, ty). Navy discs, white
     Manrope numbers. The style brief allows at most 4 per figure;
  3. `crop` = [x1, y1, x2, y2] keeps what matters (marks are placed in source
     pixels, before the crop);
  4. a device frame (`frame`): "panel" (thin rounded bezel), "phone" (rounded
     phone body), "card" (rounded corners only) or "none"; default: panel for
     src under lcd/, phone for src under app/. Soft shadow, white background.

The untouched original stays in img/orig/; the figure is written to img/fig/.

figures.toml:
    [[figure]]
    src   = "lcd/sim-home.png"
    out   = "panel-home.png"
    marks = [[950, 20, 1], [120, 300, 2, 200, 330]]
    blurs = [[x1, y1, x2, y2]]
    masks = [[x1, y1, x2, y2]]
    blanks = [[x1, y1, x2, y2]]
    crop  = [x1, y1, x2, y2]
    frame = "panel"

Usage:
    annotate.py IMG_DIR                 # build every figure
    annotate.py IMG_DIR --grid SRC OUT  # SRC with a 50 px grid, to place marks
"""
import sys
import tomllib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

NAVY = (11, 42, 74)          # callout disc and leader line
WHITE = (255, 255, 255)
BEZEL_PANEL = (28, 31, 36)
BEZEL_PHONE = (24, 26, 30)
HERE = Path(__file__).resolve().parent
FONT_PATHS = [
    HERE.parent / "assets" / "fonts" / "Manrope-Bold.ttf",
    Path("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
]


def font(size):
    for p in FONT_PATHS:
        if Path(p).exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def disc_radius(img):
    w, h = img.size
    return max(14, round(w * (0.036 if h > w else 0.018)))


def hide(img, fig):
    d = ImageDraw.Draw(img)
    for x1, y1, x2, y2 in fig.get("blurs", []):
        box = (x1, y1, x2, y2)
        img.paste(img.crop(box).filter(ImageFilter.GaussianBlur(max(6, (y2 - y1) // 4))), box)
    for x1, y1, x2, y2 in fig.get("masks", []):
        d.rectangle([x1, y1, x2, y2], fill=img.getpixel((x1 - 2, y1 - 2)))
        r = max(3, (y2 - y1) // 5)
        cy = (y1 + y2) // 2
        for i in range(8):
            cx = x1 + r + i * r * 3
            if cx + r > x2:
                break
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(11, 34, 54))
    for x1, y1, x2, y2 in fig.get("blanks", []):
        d.rectangle([x1, y1, x2, y2], fill=img.getpixel((x1 - 2, y1 - 2)))
    return img


def draw_marks(img, marks):
    d = ImageDraw.Draw(img)
    r = disc_radius(img)
    f = font(round(r * 1.2))
    for m in marks:   # leader lines first, under every disc
        if len(m) == 5:
            x, y, _, tx, ty = m
            d.line([(x, y), (tx, ty)], fill=NAVY, width=max(2, r // 7))
            d.ellipse([tx - r // 4, ty - r // 4, tx + r // 4, ty + r // 4], fill=NAVY)
    for m in marks:
        x, y, n = m[:3]
        d.ellipse([x - r - 3, y - r - 3, x + r + 3, y + r + 3], fill=WHITE)
        d.ellipse([x - r, y - r, x + r, y + r], fill=NAVY)
        d.text((x, y + 1), str(n), fill=WHITE, font=f, anchor="mm")
    return img


def rounded(img, radius):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius, fill=255)
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out


def framed(img, kind):
    if kind == "none":
        return img
    w, h = img.size
    if kind == "panel":
        bezel, radius, body = max(14, w // 64), max(10, w // 90), BEZEL_PANEL
    elif kind == "phone":
        bezel, radius, body = max(14, w // 36), max(30, w // 12), BEZEL_PHONE
    else:   # card
        bezel, radius, body = 0, max(10, w // 60), None
    inner = rounded(img.convert("RGB"), max(4, radius - bezel // 2) if bezel else radius)
    dev = Image.new("RGBA", (w + 2 * bezel, h + 2 * bezel), (0, 0, 0, 0))
    if body is not None:
        ImageDraw.Draw(dev).rounded_rectangle([0, 0, dev.width - 1, dev.height - 1], radius + bezel, fill=body)
    dev.alpha_composite(inner, (bezel, bezel))
    pad = max(24, dev.width // 22)
    canvas = Image.new("RGBA", (dev.width + 2 * pad, dev.height + 2 * pad), WHITE + (255,))
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sm = Image.new("L", dev.size, 0)
    ImageDraw.Draw(sm).rounded_rectangle([0, 0, dev.width - 1, dev.height - 1], radius + bezel, fill=70)
    shadow.paste((0, 0, 0, 255), (pad, pad + pad // 4), sm)
    shadow = shadow.filter(ImageFilter.GaussianBlur(pad // 3))
    canvas.alpha_composite(shadow)
    canvas.alpha_composite(dev, (pad, pad))
    return canvas.convert("RGB")


def grid(src, out):
    img = Image.open(src).convert("RGB")
    d = ImageDraw.Draw(img)
    f = font(12)
    for x in range(0, img.width, 50):
        d.line([(x, 0), (x, img.height)], fill=(255, 0, 255) if x % 100 == 0 else (255, 180, 255), width=1)
        if x % 100 == 0:
            d.text((x + 2, 2), str(x), fill=(200, 0, 200), font=f)
    for y in range(0, img.height, 50):
        d.line([(0, y), (img.width, y)], fill=(255, 0, 255) if y % 100 == 0 else (255, 180, 255), width=1)
        if y % 100 == 0:
            d.text((2, y + 2), str(y), fill=(200, 0, 200), font=f)
    img.save(out)


def main():
    img_dir = Path(sys.argv[1])
    if len(sys.argv) > 2 and sys.argv[2] == "--grid":
        grid(sys.argv[3], sys.argv[4])
        return
    spec = tomllib.load(open(HERE / "figures.toml", "rb"))
    (img_dir / "fig").mkdir(exist_ok=True)
    for fig in spec["figure"]:
        src = img_dir / "orig" / fig["src"]
        marks = fig.get("marks", [])
        if len(marks) > 4:
            print("  NOTE %s has %d callouts (brief: at most 4)" % (fig["out"], len(marks)))
        img = hide(Image.open(src).convert("RGB"), fig)
        img = draw_marks(img, marks)
        if "crop" in fig:
            img = img.crop(tuple(fig["crop"]))
        kind = fig.get("frame", "phone" if fig["src"].startswith("app/") else "panel")
        framed(img, kind).save(img_dir / "fig" / fig["out"], optimize=True)
        print("  ", fig["out"], len(marks), "marks", kind)


if __name__ == "__main__":
    main()
