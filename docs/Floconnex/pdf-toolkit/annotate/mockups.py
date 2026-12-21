#!/usr/bin/env python3
"""
mockups.py: the drawn figures of the Floconnex guides that are not screenshots.

  installer-card.png   the Installer card in the box (Panel ID, QR, installer password under a peel strip)
  panel-placement.png  where to mount the panel: height, power point, distance to the devices
  photo-shot-list.png  the photos the guides still need, with their framing (for the person who takes them)
  add-steps.png     the Add a device step cards (the app's screens, one step number each)
  device-card-*.png    one card per device: where its button is, what to do, how the app answers, how often it reports
  device-lineup.png    the four devices (their art from the Installer app), the button to hold and how often they report

Usage: mockups.py IMG_DIR   (writes IMG_DIR/fig/<name>.png)
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = HERE.parent / "assets" / "fonts"
NAVY, TEAL, INK, MUTED, LINE, BG = (11, 42, 74), (18, 140, 150), (20, 31, 46), (96, 110, 128), (203, 213, 227), (243, 246, 250)
WHITE = (255, 255, 255)


def f(size, w="Regular"):
    return ImageFont.truetype(str(FONTS / ("Manrope-%s.ttf" % w)), size)


def shadowed(card, pad=40):
    out = Image.new("RGBA", (card.width + 2 * pad, card.height + 2 * pad), WHITE + (255,))
    sh = Image.new("L", out.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 10, pad + card.width, pad + card.height + 10], 36, fill=90)
    out.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
    out.alpha_composite(card, (pad, pad))
    return out.convert("RGB")


def installer_card():
    w, h = 1700, 1070   # 85 x 53.5 mm at 20 px/mm
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=WHITE, outline=LINE, width=3)
    d.rounded_rectangle([0, 0, w - 1, 170], 40, fill=NAVY)
    d.rectangle([0, 120, w - 1, 170], fill=NAVY)
    d.text((70, 85), "Floconnex  Installer card", font=f(64, "Bold"), fill=WHITE, anchor="lm")
    d.text((w - 70, 85), "Keep this card. Do not leave it in the home.", font=f(34), fill=(200, 215, 235), anchor="rm")
    # QR placeholder (never a live code in a picture)
    qx, qy, qs = 70, 240, 560
    d.rounded_rectangle([qx, qy, qx + qs, qy + qs], 24, fill=BG, outline=LINE, width=3)
    for fx, fy in ((qx + 60, qy + 60), (qx + qs - 200, qy + 60), (qx + 60, qy + qs - 200)):   # finder squares
        d.rounded_rectangle([fx, fy, fx + 140, fy + 140], 14, outline=(150, 162, 180), width=22)
        d.rectangle([fx + 45, fy + 45, fx + 95, fy + 95], fill=(150, 162, 180))
    for i in range(8):
        for j in range(8):
            if (i * 7 + j * 3) % 5 < 2 and not ((i < 3 and j < 3) or (i > 4 and j < 3) or (i < 3 and j > 4)):
                d.rectangle([qx + 60 + i * 55, qy + 60 + j * 55, qx + 100 + i * 55, qy + 100 + j * 55], fill=(170, 180, 196))
    d.text((qx + qs // 2, qy + qs // 2), "Sample", font=f(44, "Bold"), fill=(120, 132, 150), anchor="mm")
    d.text((qx + qs // 2, qy + qs + 50), "Scan with the Installer app", font=f(34, "SemiBold"), fill=MUTED, anchor="mm")
    x = 720
    rows = [("Panel ID", "lcd-a0b1c2d3e4f5", None), ("Username", "installer", None), ("Installer password", None, "peel")]
    y = 260
    for label, value, kind in rows:
        d.text((x, y), label, font=f(38), fill=MUTED)
        if kind == "peel":
            d.rounded_rectangle([x, y + 60, x + 860, y + 160], 18, fill=(196, 202, 212))
            for k in range(0, 820, 28):
                d.line([(x + k, y + 160), (x + k + 40, y + 60)], fill=(210, 215, 224), width=8)
            d.text((x + 430, y + 110), "Peel to read: unique to this panel", font=f(36, "SemiBold"), fill=INK, anchor="mm")
            y += 210
        else:
            d.text((x, y + 52), value, font=f(56, "Bold"), fill=INK)
            y += 170
    d.text((x, h - 110), "One password per panel, set at the factory.", font=f(32), fill=MUTED)
    d.text((x, h - 66), "Keep the card with your job records.", font=f(32), fill=MUTED)
    return shadowed(c)


def placement():
    w, h = 1800, 1050
    im = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(im)
    floor = 930
    d.rectangle([80, 60, 1000, floor], fill=BG)                       # the wall
    d.line([(60, floor), (1740, floor)], fill=INK, width=6)           # the floor
    # panel at eye height, centre 1.5 m (scale: 1 m = 500 px)
    px, py = 380, floor - 750
    d.rounded_rectangle([px - 150, py - 95, px + 150, py + 95], 16, fill=(28, 31, 36))
    d.rounded_rectangle([px - 135, py - 80, px + 135, py + 80], 8, fill=(222, 232, 245))
    d.text((px, py), "Floconnex", font=f(30, "Bold"), fill=NAVY, anchor="mm")
    # height arrow
    ax = px - 230
    d.line([(ax, py), (ax, floor)], fill=TEAL, width=5)
    d.polygon([(ax, py), (ax - 14, py + 26), (ax + 14, py + 26)], fill=TEAL)
    d.polygon([(ax, floor), (ax - 14, floor - 26), (ax + 14, floor - 26)], fill=TEAL)
    d.text((ax + 24, (py + floor) // 2), "about 1.5 m", font=f(36, "SemiBold"), fill=TEAL, anchor="lm")
    # power point and cable
    sx, sy = px + 260, floor - 150
    d.rounded_rectangle([sx - 45, sy - 45, sx + 45, sy + 45], 10, fill=WHITE, outline=INK, width=4)
    d.rectangle([sx - 18, sy - 22, sx - 8, sy + 2], fill=INK); d.rectangle([sx + 8, sy - 22, sx + 18, sy + 2], fill=INK)
    d.line([(px + 120, py + 95), (px + 120, sy), (sx - 45, sy)], fill=(120, 130, 145), width=6)
    d.text((sx + 70, sy), "Power point\n(USB adaptor)", font=f(32), fill=INK, anchor="lm")
    # do / do not
    tips = [("Indoors, where the household passes often", True), ("At least two Wi-Fi bars on a phone (2.4 GHz)", True),
            ("Not in direct sun, not on or in a metal box", False), ("Not behind a door or inside a cupboard", False)]
    y = 110
    for text, ok in tips:
        col = (22, 128, 61) if ok else (190, 40, 40)
        d.ellipse([1060, y, 1104, y + 44], fill=col)
        if ok:
            d.line([(1071, y + 23), (1079, y + 31), (1094, y + 14)], fill=WHITE, width=6)
        else:
            d.line([(1072, y + 12), (1092, y + 32)], fill=WHITE, width=6); d.line([(1092, y + 12), (1072, y + 32)], fill=WHITE, width=6)
        d.text((1124, y + 22), text, font=f(32), fill=INK, anchor="lm")
        y += 80
    # radio range
    d.text((1060, 480), "Distance to the sensors and the valve", font=f(36, "Bold"), fill=NAVY)
    cx, cy = 1190, 720
    for r in (150, 105, 60):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=TEAL, width=4)
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=NAVY)
    for i, line in enumerate(("Up to about 30 m indoors,", "through 2 to 3 walls.", "Each device should show", "signal Good or Fair.")):
        d.text((cx + 175, cy - 95 + i * 48 + (18 if i > 1 else 0)), line, font=f(32), fill=INK)
    return im


def shot_list():
    shots = [("Kit contents", "All items on a white table, top view, labels readable", "TBC-01"),
             ("Leak sensor: cover open, USR", "45° view, USR button circled, address label readable", "TBC-29"),
             ("Water meter sensor: label + USR", "Same framing as the leak sensor", "TBC-29"),
             ("Energy meter sensor: label + USR", "Same framing; the LED window visible", "TBC-29"),
             ("Main water valve: OFF button", "Front view, the OFF button circled", "TBC-29"),
             ("Leak sensor in place", "On the floor under a sink, wide enough to see where", "TBC-08"),
             ("Water meter sensor fitted", "On a typical meter, lid open, sensor seated", "TBC-06"),
             ("Energy meter sensor fitted", "Over the meter's LED, the imp/kWh print visible", "TBC-07")]
    cols, cw, ch, gap = 4, 420, 420, 30
    w = cols * cw + (cols + 1) * gap
    h = 2 * (ch + 150) + 3 * gap + 80
    im = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(im)
    d.text((gap, 30), "Photos the guides need (white background, 1600 px or more, no people, no addresses)",
           font=f(32, "Bold"), fill=NAVY)
    for i, (title, how, tbc) in enumerate(shots):
        x = gap + (i % cols) * (cw + gap)
        y = 100 + (i // cols) * (ch + 150 + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], 20, fill=BG, outline=LINE, width=3)
        for k in (1, 2):   # rule of thirds
            d.line([(x + k * cw // 3, y + 12), (x + k * cw // 3, y + ch - 12)], fill=LINE, width=2)
            d.line([(x + 12, y + k * ch // 3), (x + cw - 12, y + k * ch // 3)], fill=LINE, width=2)
        d.ellipse([x + cw // 2 - 85, y + ch // 2 - 85, x + cw // 2 + 85, y + ch // 2 + 85], outline=(232, 120, 40), width=6)
        d.text((x + cw // 2, y + ch // 2), tbc, font=f(28, "Bold"), fill=MUTED, anchor="mm")
        d.text((x, y + ch + 18), title, font=f(25, "Bold"), fill=INK)
        words, line, ly = how.split(), "", y + ch + 60
        for wd in words:
            if d.textlength(line + " " + wd, font=f(24)) > cw:
                d.text((x, ly), line.strip(), font=f(24), fill=MUTED); ly += 32; line = ""
            line += " " + wd
        d.text((x, ly), line.strip(), font=f(24), fill=MUTED)
    return im


def device_lineup(img_dir):
    devs = [("leak-sensor", "Leak sensor", "SET", "About every 2 minutes"),
            ("water-meter", "Water meter sensor", "USR", "About every 2 minutes"),
            ("energy-meter", "Energy meter sensor", "USR", "About every 2 minutes"),
            ("main-water-valve", "Main water valve", None, "About every 15 minutes")]
    cw, gap = 400, 30
    w, h = 4 * cw + 5 * gap, 560
    im = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(im)
    for i, (art, name, button, reports) in enumerate(devs):
        x = gap + i * (cw + gap)
        d.rounded_rectangle([x, 20, x + cw, h - 20], 28, fill=BG, outline=LINE, width=3)
        a = Image.open(img_dir / "art" / (art + ".png")).convert("RGBA").resize((210, 210), Image.LANCZOS)
        im.paste(a, (x + (cw - 210) // 2, 50), a)
        d.text((x + cw // 2, 300), name, font=f(34, "Bold"), fill=INK, anchor="mm")
        chip = ("Turn over · hold SET 3 s" if button == "SET" else "Open cover · hold USR 3 s") if button else "New: wait 1 minute"
        size = 26
        tw = d.textlength(chip, font=f(size, "Bold"))
        d.rounded_rectangle([x + cw // 2 - tw / 2 - 22, 345, x + cw // 2 + tw / 2 + 22, 405], 30, fill=NAVY)
        d.text((x + cw // 2, 375), chip, font=f(size, "Bold"), fill=WHITE, anchor="mm")
        d.text((x + cw // 2, 440), ("No cover to open" if button == "SET" else "Close the cover when added") if button else "Used before: OFF (0 %), hold OFF 1 s twice", font=f(24, "SemiBold") if button else f(19, "SemiBold"), fill=NAVY, anchor="mm")
        if not button:
            d.text((x + cw // 2, 474), "Reports by itself:", font=f(24), fill=MUTED, anchor="mm")
        if button:
            d.text((x + cw // 2, 474), "Reports by itself:", font=f(24), fill=MUTED, anchor="mm")
        d.text((x + cw // 2, 508), reports, font=f(28, "SemiBold"), fill=INK, anchor="mm")
    return im


def disc(d, x, y, n, r=34):
    d.ellipse([x - r - 3, y - r - 3, x + r + 3, y + r + 3], fill=WHITE)
    d.ellipse([x - r, y - r, x + r, y + r], fill=NAVY)
    d.text((x, y + 1), str(n), font=f(round(r * 1.2), "Bold"), fill=WHITE, anchor="mm")


def wrap(d, text, font, width):
    lines, line = [], ""
    for wd in text.split():
        if line and d.textlength(line + " " + wd, font=font) > width:
            lines.append(line)
            line = wd
        else:
            line = (line + " " + wd).strip()
    return lines + [line]


def step_strip(img_dir, cells):
    """cells: [(figure file, caption)] side by side, a caption under each phone."""
    cw, gap, cap_h = 560, 40, 130
    phones = []
    for name, _ in cells:
        im = Image.open(img_dir / "fig" / name).convert("RGB")
        phones.append(im.resize((cw, round(im.height * cw / im.width)), Image.LANCZOS))
    h = max(p.height for p in phones) + cap_h
    out = Image.new("RGB", (len(cells) * cw + (len(cells) + 1) * gap, h), WHITE)
    d = ImageDraw.Draw(out)
    for i, ((_, cap), p) in enumerate(zip(cells, phones)):
        x = gap + i * (cw + gap)
        out.paste(p, (x, 0))
        for k, line in enumerate(wrap(d, cap, f(34, "Bold"), cw)):
            d.text((x + cw // 2, p.height + 14 + k * 44), line, font=f(34, "Bold"), fill=INK, anchor="mt")
    return out


def step_grid(img_dir, cells, per_row=4, cw=560):
    """The Add a device steps as picture cards, per_row to a row (the last row centred), a bold action under each."""
    gap, cap_h = 40, 100
    phones = []
    for name, _ in cells:
        im = Image.open(img_dir / "fig" / name).convert("RGB")
        phones.append(im.resize((cw, round(im.height * cw / im.width)), Image.LANCZOS))
    ph = max(p.height for p in phones)
    rows = [list(range(i, min(i + per_row, len(cells)))) for i in range(0, len(cells), per_row)]
    W = per_row * cw + (per_row + 1) * gap
    out = Image.new("RGB", (W, len(rows) * (ph + cap_h)), WHITE)
    d = ImageDraw.Draw(out)
    for r, idx in enumerate(rows):
        x0 = (W - (len(idx) * cw + (len(idx) - 1) * gap)) // 2
        for j, i in enumerate(idx):
            x = x0 + j * (cw + gap)
            y = r * (ph + cap_h)
            out.paste(phones[i], (x, y))
            for k, line in enumerate(wrap(d, cells[i][1], f(36, "Bold"), cw)):
                d.text((x + cw // 2, y + ph + 12 + k * 46), line, font=f(36, "Bold"), fill=INK, anchor="mt")
    return out


def thumb_row(img_dir, cells, box=(440, 520)):
    """A row of thumbnails fitted into equal boxes, a bold caption under each (the after-reset checklist)."""
    gap, cap_h = 30, 170
    out = Image.new("RGB", (len(cells) * box[0] + (len(cells) + 1) * gap, box[1] + cap_h), WHITE)
    d = ImageDraw.Draw(out)
    for i, (name, cap) in enumerate(cells):
        x = gap + i * (box[0] + gap)
        d.rounded_rectangle([x, 0, x + box[0], box[1]], 28, fill=BG, outline=LINE, width=3)
        im = Image.open(img_dir / "fig" / name).convert("RGBA")
        im.thumbnail((box[0] - 30, box[1] - 30), Image.LANCZOS)
        out.paste(im, (x + (box[0] - im.width) // 2, (box[1] - im.height) // 2), im)
        for k, line in enumerate(wrap(d, cap, f(32, "Bold"), box[0])):
            d.text((x + box[0] // 2, box[1] + 16 + k * 42), line, font=f(32, "Bold"), fill=INK, anchor="mt")
    return out


def erased_kept():
    """What a factory reset erases and what stays: two cards with a red cross / green check on each line. The lines are
    the panel's own Factory reset page and the app's dialog."""
    erased = ["Wi-Fi network and password", "Settings, PINs and the console password", "Rooms and schedules",
              "LoRa devices, their keys and the channel", "Meter and event history on the panel", "The link to this home"]
    kept = ["Your account and your other homes", "The home's history and its devices in the app", "This panel's identity and certificates",
            "The factory installer set-up", "The installed software", ""]
    w, h, gap = 1150, 640, 40
    out = Image.new("RGB", (2 * w + 3 * gap, h + 2 * gap), WHITE)
    d = ImageDraw.Draw(out)
    for c, (title, lines, col, mark) in enumerate([("Erased", erased, (178, 38, 30), "x"), ("Stays", kept, (28, 130, 80), "ok")]):
        x0 = gap + c * (w + gap)
        d.rounded_rectangle([x0, gap, x0 + w, gap + h], 36, fill=BG, outline=LINE, width=4)
        d.text((x0 + 50, gap + 36), title, font=f(52, "Bold"), fill=col)
        for i, text in enumerate(lines):
            if not text:
                continue
            cy = gap + 150 + i * 80
            cx = x0 + 78
            d.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], fill=col)
            if mark == "x":
                d.line([cx - 11, cy - 11, cx + 11, cy + 11], fill=WHITE, width=7)
                d.line([cx - 11, cy + 11, cx + 11, cy - 11], fill=WHITE, width=7)
            else:
                d.line([cx - 13, cy + 1, cx - 4, cy + 11, cx + 14, cy - 11], fill=WHITE, width=7, joint="curve")
            d.text((x0 + 130, cy), text, font=f(38, "SemiBold"), fill=INK, anchor="lm")
    return out


def device_card(img_dir, title, art, photo, rows, reports, note=None):
    """A compact picture card: the device art, the annotated button photo (disc 1 on the button) and the short lines.
    rows: [(disc number or None, text)]; reports: how often it reports."""
    w, h = 1600, 560
    c = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([4, 4, w - 5, h - 5], 36, fill=BG, outline=LINE, width=4)
    a = Image.open(img_dir / "orig" / "art" / art).convert("RGBA")
    a.thumbnail((250, 300), Image.LANCZOS)
    c.paste(a, (40 + (250 - a.width) // 2, (h - a.height) // 2), a)
    ph = Image.open(img_dir / "fig" / photo).convert("RGB").resize((440, 440), Image.LANCZOS)
    mask = Image.new("L", ph.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, 439, 439], 28, fill=255)
    c.paste(ph, (330, 60), mask)
    x, y, tw = 840, 52, 700
    d.text((x, y), title, font=f(48, "Bold"), fill=NAVY)
    y += 82
    for n, text in rows:
        if n is not None:
            disc(d, x + 26, y + 26, n, 26)
        for k, line in enumerate(wrap(d, text, f(34, "SemiBold"), tw - 70)):
            d.text((x + 70, y + k * 42), line, font=f(34, "SemiBold"), fill=INK)
        y += max(1, len(wrap(d, text, f(34, "SemiBold"), tw - 70))) * 42 + 22
    y = max(y, 340)
    d.line([(x, y), (x + tw, y)], fill=LINE, width=3)
    y += 20
    for label, text in note_rows(reports):
        d.text((x, y), label, font=f(28, "Bold"), fill=TEAL)
        for k, line in enumerate(wrap(d, text, f(30), tw - 190)):
            d.text((x + 190, y + k * 38), line, font=f(30), fill=INK)
        y += max(1, len(wrap(d, text, f(30), tw - 190))) * 38 + 10
    return c


def note_rows(reports):
    return reports


def main():
    out = Path(sys.argv[1]) / "fig"
    out.mkdir(exist_ok=True)
    placement().save(out / "panel-placement.png", optimize=True)
    shot_list().save(out / "photo-shot-list.png", optimize=True)
    device_lineup(Path(sys.argv[1])).save(out / "device-lineup.png", optimize=True)
    img = Path(sys.argv[1])
    step_grid(img, [("app-step-choose.png", "Tap the device type"), ("app-step-id.png", "Type the ID"),
                    ("app-step-meter.png", "Meters: type two numbers"), ("app-step-join.png", "Hold its button 3 s"),
                    ("app-step-heard.png", "Wait: your panel heard it"), ("app-step-name.png", "Name it, pick a room"),
                    ("app-step-done.png", "Tap Done")]).save(out / "add-steps.png", optimize=True)
    step_grid(img, [("app-reset-1.png", "Tap Factory reset panel"), ("app-reset-2.png", "Read it, tap Continue"),
                    ("app-reset-3.png", "Type the panel name"), ("app-reset-4.png", "Panel is resetting")]).save(out / "reset-app-steps.png", optimize=True)
    step_grid(img, [("panel-reset-1.png", "Settings: Factory reset"), ("panel-reset-2.png", "Read what is erased"),
                    ("panel-reset-3.png", "Hold the button 3 s"), ("panel-reset-4.png", "Telling your home, then it restarts")],
              per_row=2, cw=1100).save(out / "reset-panel-steps.png", optimize=True)
    erased_kept().save(out / "reset-erased-kept.png", optimize=True)
    thumb_row(img, [("panel-welcome.png", "1 Set up the panel (chapter 5)"), ("panel-link-code.png", "2 Link it again (chapter 6)"),
                    ("app-lora-channel.png", "3 Set the radio channel (chapter 7)"), ("app-step-choose.png", "4 Add each device (chapter 8)"),
                    ("app-home.png", "5 Check Home (chapter 9)")]).save(out / "reset-next-steps.png", optimize=True)
    cards = {
        "leak": ("Water leak sensor", "leak-sensor-art.png", "art-leak-set.png",
                 [(1, "Turn it over. Hold SET for 3 s. No cover to open.")],
                 [("App says", "Listening on CH2, then Your panel heard it."), ("Reports", "About every 2 minutes, and at once when wet or dry.")]),
        "water": ("Water meter sensor", "water-meter-art.png", "art-meter-usr.png",
                  [(1, "Open the cover (4 screws). Hold USR for 3 s."), (None, "Close the cover once the app shows it added.")],
                  [("App says", "Listening on CH2, then Your panel heard it."), ("Reports", "About every 2 minutes.")]),
        "energy": ("Energy meter sensor", "energy-meter-art.png", "art-meter-usr.png",
                   [(1, "Open the cover (4 screws). Hold USR for 3 s."), (None, "Close the cover once the app shows it added.")],
                   [("App says", "Listening on CH2, then Your panel heard it."), ("Reports", "About every 2 minutes.")]),
        "valve": ("Main water valve", "valve-art.png", "art-valve-off.png",
                  [(None, "New valve: just wait. It wakes about every minute."), (1, "Used before: set it to OFF (0 %), then hold OFF for 1 s, twice.")],
                  [("App says", "Listening on CH2, then Your panel heard it."), ("Reports", "About every 15 minutes. A command waits for its next report.")]),
    }
    for key, (title, art, photo, rows, rep) in cards.items():
        device_card(img, title, art, photo, rows, rep).save(out / ("device-card-%s.png" % key), optimize=True)
    print("  mockups: panel-placement, photo-shot-list, add-steps, device cards")


if __name__ == "__main__":
    main()
