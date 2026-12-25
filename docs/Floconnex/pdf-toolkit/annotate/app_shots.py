#!/usr/bin/env python3
"""
app_shots.py: the phone app's raw pictures of the User Guide, copied from the app's reference screenshots.

Usage (run again for every new app commit; the app repo is only read, with `git show`):
    app_shots.py <app repo> <commit>

It writes img/orig/app/G-<name>.png, where <name> is the figure in figures.toml without "app-". Some goldens
carry real-looking device IDs or a panel's MAC tail: RETOUCH paints sample values over them. The raws are
public, so the script stops when a text it must paint over is no longer where it was measured: look at that
golden, measure the box again and update the entry (`--hash` prints the new fingerprint). A NEW golden, or
new text in one, is not detected: look at every changed raw before you commit it.
After a run, check the callout positions in figures.toml against the pictures.
"""
import hashlib
import io
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "img" / "orig" / "app"
FONTS = HERE.parent / "assets" / "fonts"   # Manrope, the app's own font
MONO = ["/usr/share/fonts/truetype/noto/NotoSansMono-Regular.ttf",   # the app's ID rows are monospace
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"]
HEIGHT = 1704   # one phone screen; a shorter golden (a sheet or dialog alone) is centred on its own background

# guide picture -> golden id (app/src/test/screenshots/ST-APP-<id>-light.png)
SHOTS = {
    "welcome": "ONB-103", "create-account": "ONB-109", "allow-alerts": "ONB-115", "no-home": "ONB-129",
    "home": "HOME-101", "leak": "LEAK-101", "dry-popup": "HOME-118",
    "water": "WATER-101", "close-valve": "WATER-109", "electrical": "ENERGY-101",
    "onboard-channel": "LORA-048", "onboard-channel-set": "LORA-049", "lora-channel": "LORA-031",
    "step-choose": "LORA-046", "step-join": "LORA-006", "join-valve": "LORA-008", "step-heard": "LORA-047",
    "step-name": "LORA-011", "step-water-meter": "LORA-070", "step-meter": "LORA-005",
    "meter-summary": "LORA-193", "step-done": "LORA-194", "find-button": "LORA-004", "already-in-home": "LORA-025",
    "devices-hub": "PROF-105", "device-page": "PROF-070", "device-settings": "LORA-040", "room-sheet": "LORA-042",
    "rooms": "ROOM-001", "panel-sheet": "PROF-080", "reset-warning": "PROF-130", "reset-hold": "PROF-132",
    "home-location": "PROF-115", "currency-sheet": "PROF-037", "currency-confirm": "PROF-039", "rates": "PROF-009",
    "update": "PROF-142",
}

# Sample values, the same as the panel pictures (sim-neutral-data.sh).
LEAK_ID, METER_ID = "A1C0B2D3", "B4C0D5E6"

# picture -> texts to replace, in golden pixels. box = the area cleared (filled with its own top-left colour);
# print = fingerprint of the golden inside the box; size = font size of the new text;
# at = (x, baseline) of the new text, x is the centre when "mid" is set.
RETOUCH = {
    "devices-hub": [
        dict(box=(180, 708, 330, 737), print="a3c81d2e48a2", size=26, new=LEAK_ID, font="mono", at=(184, 731)),
        dict(box=(180, 901, 330, 930), print="2b7404b20137", size=26, new=METER_ID, font="mono", at=(184, 924)),
    ],
    "device-page": [
        dict(box=(28, 108, 570, 182), print="f822022ef780", size=66, new="Water meter", font="Bold", at=(33, 164)),
    ],
    "step-choose": [
        dict(box=(56, 1196, 300, 1238), print="8435d64d4bd3", size=34, new=LEAK_ID, font="Regular", at=(64, 1228)),
    ],
    "find-button": [
        dict(box=(232, 931, 640, 964), print="fea9798ca1c3", size=26,
             new="Ends in %s. Check the label." % LEAK_ID[-4:], font="Regular", at=(237, 955)),
    ],
    "panel-sheet": [
        dict(box=(200, 315, 590, 368), print="14e1f7636116", size=39, new="Hallway panel", font="Bold",
             at=(393, 355), mid=True),
        dict(box=(120, 535, 500, 585), print="d72ea4645b2f", size=33, new="Hallway panel", font="Regular",
             at=(129, 571)),
    ],
}

# The panel-sheet golden was taken with a panel too old for a reset, so that row is greyed out. The guide
# shows the usual state: undo the fade over the row and write the normal line (app string
# devices_panel_factory_reset_subtitle) under the title.
RESET_ROW = (100, 772, 686, 920)
RESET_SUB = dict(box=(222, 836, 610, 908), print="5258aaf8665d", size=25,
                 new="Erase the panel and start over", font="Regular", at=(224, 861))
FADE = 0.45


def font_for(kind, size):
    path = next((p for p in MONO if Path(p).exists()), None) if kind == "mono" else str(FONTS / ("Manrope-%s.ttf" % kind))
    if path is None:
        sys.exit("error: no monospace font; install fonts-noto-mono or fonts-dejavu")
    return ImageFont.truetype(path, size)


def fingerprint(img, box):
    return hashlib.sha256(img.crop(box).tobytes()).hexdigest()[:12]


def check(img, name, spec):
    """Stop if the golden no longer shows, inside the box, what was there when the box was measured."""
    got = fingerprint(img, spec["box"])
    if "--hash" in sys.argv:
        print('%s %s print="%s"' % (name, spec["box"], got))
    elif got != spec["print"]:
        sys.exit("error: %s: the text in box %s is not the one that was measured. Look at golden %s and update RETOUCH."
                 % (name, spec["box"], SHOTS[name]))


def ink(img, box):
    """The text colour in a box: its darkest pixel."""
    return min((c for _, c in img.crop(box).getcolors(1 << 20)), key=sum)


def replace(img, spec, colour):
    d = ImageDraw.Draw(img)
    x1, y1, x2, y2 = spec["box"]
    d.rectangle([x1, y1, x2 - 1, y2 - 1], fill=img.getpixel((x1, y1)))
    d.text(spec["at"], spec["new"], fill=colour, font=font_for(spec["font"], spec["size"]),
           anchor="ms" if spec.get("mid") else "ls")


def retouch(img, name):
    specs = RETOUCH.get(name, [])
    for s in specs:
        check(img, name, s)
    if name == "panel-sheet":
        # the line under "Unlink this panel": the model for the new line's colour
        sub_colour = ink(img, (222, 1000, 610, 1032))
        check(img, name, RESET_SUB)
        row = img.crop(RESET_ROW)
        bg = row.getpixel((0, 0))
        row = Image.merge("RGB", [band.point(lambda p, b=b: max(0, round(b - (b - p) / FADE)))
                                  for band, b in zip(row.split(), bg)])
        img.paste(row, RESET_ROW[:2])
        replace(img, RESET_SUB, sub_colour)
    for s in specs:
        replace(img, s, ink(img, s["box"]))
    return img


def golden(repo, commit, gid):
    path = "%s:app/src/test/screenshots/ST-APP-%s-light.png" % (commit, gid)
    r = subprocess.run(["git", "-C", repo, "show", path], capture_output=True)
    if r.returncode:
        sys.exit("error: " + r.stderr.decode().strip())
    return r.stdout


def main():
    args = [a for a in sys.argv[1:] if a != "--hash"]
    if len(args) != 2:
        sys.exit(__doc__)
    done = {}
    for name, gid in SHOTS.items():
        img = retouch(Image.open(io.BytesIO(golden(args[0], args[1], gid))).convert("RGB"), name)
        if img.height < HEIGHT:
            full = Image.new("RGB", (img.width, HEIGHT), img.getpixel((0, 0)))
            full.paste(img, (0, (HEIGHT - img.height) // 2))
            img = full
        done[name] = img
    if "--hash" in sys.argv:
        return
    for name, img in done.items():   # written only when every picture passed its checks
        img.save(OUT / ("G-%s.png" % name), optimize=True)
    print("%d pictures written to %s" % (len(done), OUT))


if __name__ == "__main__":
    main()
