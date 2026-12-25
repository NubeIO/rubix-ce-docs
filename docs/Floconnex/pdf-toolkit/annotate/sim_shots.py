#!/usr/bin/env python3
"""
sim_shots.py: capture the wall-panel pictures of the Floconnex guides from the
firmware simulator (allianz-dashboard-lcd-firmware, `lcd-os-sim`).

The simulator draws the same generated screens as the panel and writes the
frame (RGB565, 1024 x 600) with --shot. Each entry below is one picture.

Neutral data only: the simulator's sample names are replaced by
sim-neutral-data.sh (next to this file; run it on the firmware checkout
before building): the owner "Sample User", the device address A1C0B2D3, the
Panel ID lcd-a0b1c2d3e4f5, "Main water valve", "Water meter". The Wi-Fi name is
Home-WiFi (ALZ_SIM_SSID). Every shot is checked: its on-screen texts must hold
only the sample data (leaks()).

Build the simulator first (firmware repo, firmware/):
    <this folder>/sim-neutral-data.sh $PWD
    cmake -S sdk/firmware/sim -B build-sim-alz -DLCD_PROJECT_DIR=$PWD \
          -DLCD_PRODUCT_DIR=$PWD/vendor/nube/allianz/product -DLCD_SIM_PRODUCT_CODEGEN=ON -DALZ_SIM_DEMO_DATA=1 \
          -DCMAKE_C_FLAGS="-DLV_USE_QRCODE=1 -DLV_USE_RLE=1 -DLV_BIN_DECODER_RAM_LOAD=1" (same CXX flags)
    cmake --build build-sim-alz -j8 --target lcd-os-sim

Usage:
    sim_shots.py SIM_BINARY OUT_DIR [name ...]
"""
import os
import struct
import subprocess
import sys
import time

from PIL import Image

W, H = 1024, 600
import re

# Every shot's on-screen texts must hold only the neutral sample data. Rules, not a list of real names:
# - a Panel ID other than the sample one, a device address other than the sample one;
# - the simulator's own test names; an add flow stopped at the address step.
FORBIDDEN = ("TestLeak", "BenchFake", "Sim water meter", "Valve Test", "MainValve", "Not a LoRa address")
SAMPLE_PANEL = "lcd-a0b1c2d3e4f5"
SAMPLE_ADDRESS = re.compile(r"A1C0B2D[0-9A-F]|B4C0D5E6")   # listed sample devices (+ row) | the one the add flow adds


LAYOUT = re.compile(r"OS\|layout .* x=(?P<x>-?\d+) y=(?P<y>-?\d+) w=(?P<w>\d+) h=(?P<h>\d+) .* bw=(?P<bw>\d+) .* "
                    r"bg=[0-9a-f]+/(?P<bga>\d+) .* paint=(?P<paint>[01]) .*txt='(?P<txt>.*)'$")


def redact(boxes):
    """The label under a "Password" label holds the value (a dev image shows its default): never keep it in a layout."""
    out = list(boxes)
    for i, b in enumerate(out):
        if b.split("\t")[5] == "Password":
            for j in range(i + 1, min(i + 4, len(out))):
                f = out[j].split("\t")
                if f[5] and f[5] not in ("Default", "Set by installer"):
                    out[j] = "\t".join(f[:5] + ["[hidden]"])
                    break
    return out


def leaks(texts):
    bad = [w for w in FORBIDDEN if any(w in t for t in texts)]
    for t in texts:
        bad += [m for m in re.findall(r"lcd-[0-9a-f]{12}", t) if m != SAMPLE_PANEL]
        bad += [m for m in re.findall(r"\b[0-9A-F]{2}C0[0-9A-F]{4}\b", t) if not SAMPLE_ADDRESS.fullmatch(m)]
    return sorted(set(bad))

# ALZ_SIM_MOTION=0 is the panel's Motion off: rings and ripples stand still, so no picture catches an animation half way.
BASE_ENV = {"ALZ_SIM_SSID": "Home-WiFi", "SIM_FIXED_EPOCH": "1796778000", "SDL_VIDEODRIVER": "offscreen",
            "SDL_RENDER_DRIVER": "software", "ALZ_SIM_MOTION": "0", "ALZ_SIM_OWNER": "Sample User"}


def app(screen, state="", **env):
    """A product page (alz_<screen>_gen) in a simulator state."""
    return (["--open", "alz_%s_gen" % screen, "/"], dict(env, ALZ_SIM_STATE=state))


def about(store, *args, **env):
    """Settings > About this panel in a software-update state (SDK SimUpdateOps). Running v0.10.25, earlier v0.10.24;
    the simulator always offers v0.11.0. The simulator draws the generic About page (its side menu is not the
    Floconnex one): figures.toml crops the update card only."""
    e = {"LCD_SIM_OTA_STORE": store, "LCD_SIM_OTA_VERSION": "0.10.25", "LCD_SIM_OTA_OTHER": "0.10.24"}
    e.update(env)
    return (["--open", "settings", "/about", "--settle", "2500"] + list(args), e)


ADD = dict(ALZ_SIM_DEVICES="3")
SHOTS = {
    # Location sheet with the suburb search (0.10.18): the Home Address row, "Richmond" typed
    "sim-place-address":      app("settings", "place-search", ALZ_SIM_PICK_FOR="place", ALZ_SIM_SEARCH_TYPE="Richmond"),
    # Time zone sheet with the suburb search (0.10.18): the main cities, then "Ric" typed (Richmond, VIC among the results)
    "sim-place-current":      app("settings", "place-search", ALZ_SIM_PICK_FOR="zone"),
    "sim-place-quick-picks":  app("settings", "place-search", ALZ_SIM_PICK_FOR="zone", ALZ_SIM_PLACE_CHANGE="1"),
    "sim-place-results":      app("settings", "place-search", ALZ_SIM_PICK_FOR="zone", ALZ_SIM_SEARCH_TYPE="Ric"),
    "sim-place-after-pick":   (["--hold", "5000", "--open", "alz_settings_gen", "/"], dict(ALZ_SIM_STATE="place-search", ALZ_SIM_PICK_FOR="zone", ALZ_SIM_SEARCH_TYPE="Ric", ALZ_SIM_SEARCH_PICK="5")),
    "sim-place-weather":      (["--hold", "5000", "--open", "alz_settings_gen", "/"], dict(ALZ_SIM_STATE="place-search", ALZ_SIM_PICK_FOR="zone", ALZ_SIM_SEARCH_TYPE="Ric", ALZ_SIM_SEARCH_PICK="5", ALZ_SIM_AFTER_PICK="weather")),
    "sim-place-no-hits":      app("settings", "place-search", ALZ_SIM_PICK_FOR="zone", ALZ_SIM_SEARCH_TYPE="Zzzq"),
    "sim-place-offline":      app("settings", "place-search", ALZ_SIM_PICK_FOR="zone", ALZ_SIM_SEARCH_TYPE="Richmond", ALZ_SIM_SEARCH_NET="offline"),
    # first run
    "sim-setup-welcome":      app("setup_welcome"),
    "sim-setup-wifi-list":    app("setup_wifi", "wifi-list"),
    "sim-setup-wifi-chosen":  app("setup_wifi", "wifi-chosen"),
    "sim-setup-wifi-joined":  app("setup_wifi", "wifi-joined"),
    "sim-setup-zone":         app("setup_zone"),
    "sim-setup-zone-picker":  app("setup_zone", "zone-picker"),
    "sim-link-setup":         app("link_app", "link-online", ALZ_SIM_SETUP="1"),
    "sim-link-app":           app("link_app", "link-online"),
    "sim-linked":             app("linked", "linked-named"),
    "sim-setup-ready":        app("setup_ready", "ready-prov"),
    "sim-setup-ready-freq":   app("setup_ready", "ready-freq"),
    "sim-setup-lock":         app("setup_lock", "boot-unprov"),
    # every day
    "sim-home":               app("home", "", ALZ_SIM_HEADER="linked"),
    "sim-home-battery-low":   app("home", "banner-battery-low", ALZ_SIM_HEADER="linked"),
    "sim-home-battery-crit":  app("home", "banner-battery-critical", ALZ_SIM_HEADER="linked"),
    "sim-electrical":         app("electrical", "", ALZ_SIM_HEADER="linked", ALZ_SIM_COST_METERS="2"),
    "sim-health":             app("analysis", "analysis-month-water", ALZ_SIM_HEADER="linked", ALZ_SIM_CLOUD_FIGURES="0,7",
                                  ALZ_SIM_CLOUD_HEALTH="84,fair,82,90,100|Water use much higher than usual (-6)|Leak sensor battery low (-4)"),
    "sim-water":              app("water", "valves-1", ALZ_SIM_HEADER="linked", ALZ_SIM_WATER_METERS="1"),
    "sim-valve-confirm":      app("water", "valves-1", ALZ_SIM_HEADER="linked", ALZ_SIM_WATER_METERS="1", ALZ_SIM_VALVE_SHEET="confirm", ALZ_SIM_SHEET_ON_PAGE="1"),
    "sim-valve-closing":      app("water", "valves-1-busy", ALZ_SIM_HEADER="linked", ALZ_SIM_WATER_METERS="1"),
    "sim-valve-closed":       app("water", "valves-1-closed", ALZ_SIM_HEADER="linked", ALZ_SIM_WATER_METERS="1", ALZ_SIM_VALVE_MAIN="closed"),
    # settings
    "sim-settings-display":   app("settings", "linked-named", ALZ_SIM_HEADER="linked"),
    "sim-settings-more-row":  app("settings", "linked-named", ALZ_SIM_HEADER="linked", ALZ_SIM_SCROLL_TO="card_display"),
    "sim-display-more":       (["--open", "settings", "/display", "--settle", "2500"], dict(ALZ_SIM_SYSTEM_SLOTS="1")),
    "sim-settings-top":       app("settings", "linked-named"),
    "sim-settings-unlinked":  app("settings", "unlinked-panel"),
    "sim-installer-qr-set":   app("installer_qr", "iqr-stored"),
    "sim-installer-qr-setup": app("installer_qr", "iqr-setup-default"),
    "sim-factory-reset":      app("factory_reset", "reset-ready"),
    "sim-factory-reset-holding":   app("factory_reset", "reset-holding"),
    "sim-factory-reset-resetting": app("factory_reset", "reset-resetting"),
    "sim-settings-factory-row":    app("settings", "linked-named", ALZ_SIM_HEADER="linked", ALZ_SIM_SCROLL_TO="row_factory_reset"),
    # system configuration, water devices
    "sim-systemconfig":       app("systemconfig", "", **ADD),
    "sim-water-details":      app("systemconfig", "device-details-water", ALZ_SIM_DETAILS_LIVE="1", ALZ_SIM_VALVES="1", **ADD),
    "sim-water-devices":      app("systemconfig", "device-devices", **ADD),
    # 0.10.18 (#565): every look of the list: sensor art, Online / Offline / Late / Waiting pills (ALZ_SIM_DEVICE_MIX)
    "sim-water-devices-pills": app("systemconfig", "device-devices", ALZ_SIM_DEVICES="6", ALZ_SIM_DEVICE_MIX="1"),
    "sim-device-edit":        app("systemconfig", "device-edit", **ADD),
    "sim-water-pulses-row":   app("systemconfig", "device-edit-water-meter", ALZ_SIM_WATER_METER="1"),
    "sim-water-pulses-sheet": app("systemconfig", "device-pulses-water", ALZ_SIM_WATER_METER="1"),
    "sim-device-remove":      app("systemconfig", "device-remove", **ADD),
    "sim-leak-protection":    app("systemconfig", "device-leak", ALZ_SIM_VALVES="1", ALZ_SIM_LEAK_PROT="on", **ADD),
    # add a LoRa device on the panel
    "sim-add-frequency":      app("systemconfig", "device-add-frequency", ALZ_SIM_CHANNEL="fresh"),
    "sim-add-kind":           app("systemconfig", "device-add-kind"),
    "sim-add-address":        app("systemconfig", "device-add-address"),
    "sim-add-key":            app("systemconfig", "device-add-key"),
    "sim-add-name":           app("systemconfig", "device-add-name"),
    "sim-add-review":         app("systemconfig", "device-add-review"),
    "sim-add-waiting":        app("systemconfig", "device-add-waiting"),
    "sim-add-waiting-meter":  app("systemconfig", "device-add-waiting", ALZ_SIM_KIND="1", ALZ_SIM_ADD_NAME="Water meter"),
    "sim-add-waiting-valve":  app("systemconfig", "device-add-waiting", ALZ_SIM_KIND="2", ALZ_SIM_ADD_NAME="Main water valve"),
    "sim-add-joined":         app("systemconfig", "device-add-joined"),
    "sim-add-failed":         app("systemconfig", "device-add-failed"),
    "sim-add-timeout":        app("systemconfig", "device-add-timeout"),
    "sim-add-late":           app("systemconfig", "device-add-late"),
    # software update (About this panel)
    "sim-about-uptodate":     about("uptodate"),
    "sim-about-available":    about("available"),
    "sim-about-installing":   about("installing"),
    "sim-about-check-failed": about("failed"),
    "sim-about-install-failed": about("installfailed"),
    "sim-about-trial":        about("updated", LCD_SIM_OTA="trial"),
    "sim-about-rollback":     about("uptodate", "--click", "update_rollback"),
}


def raw_to_png(raw, png):
    data = open(raw, "rb").read()
    px = struct.unpack("<%dH" % (W * H), data[: W * H * 2])
    img = Image.new("RGB", (W, H))
    img.putdata([(((v >> 11) & 31) * 255 // 31, ((v >> 5) & 63) * 255 // 63, (v & 31) * 255 // 31) for v in px])
    img.save(png)


def scrub(name, png):
    """Blur and mask the raw picture itself, not only the figure: the raw files are published too (img/orig/lcd).
    Uses the blurs / masks of every figures.toml entry made from this shot (QR codes, Panel IDs, passwords)."""
    import tomllib
    from PIL import ImageDraw, ImageFilter
    figs = tomllib.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures.toml"), "rb"))["figure"]
    mine = [f for f in figs if f.get("src") == "lcd/%s.png" % name]
    blurs = [b for f in mine for b in f.get("blurs", []) if all(isinstance(v, int) for v in b)]
    masks = [m for f in mine for m in f.get("masks", []) if all(isinstance(v, int) for v in m)]
    if not blurs and not masks:
        return
    img = Image.open(png).convert("RGB")
    for b in blurs:
        r = img.crop(tuple(b))
        for _ in range(3):
            r = r.filter(ImageFilter.GaussianBlur(12))
        r = r.resize((max(1, r.width // 16), max(1, r.height // 16))).resize(r.size).filter(ImageFilter.GaussianBlur(8))
        img.paste(r, tuple(b[:2]))
    d = ImageDraw.Draw(img)
    for m in masks:
        d.rectangle(m, fill=img.getpixel((max(0, m[0] - 2), max(0, m[1] - 2))))
    img.save(png)


# Console pictures. Leak alerts: the panel's own leak alert (AllianzLeakAlert, the v4 dialog) run through the simulator console with
# ALZ_SIM_LEAK_FLOW (store steps written to a file), then `os shot`. name: (steps, extra env)
CONSOLE_SHOTS = {
    "sim-leak-dialog":  (["wet0", "wet"], {"ALZ_SIM_LEAK_VALVE": "open", "ALZ_SIM_HEADER": "linked"}),
    "sim-leak-stopped": (["wet0", "wet", "dry"], {"ALZ_SIM_LEAK_VALVE": "open", "ALZ_SIM_HEADER": "linked",
                         "ALZ_SIM_LEAK_RAISED_AGO_MIN": "25"}),
    # The password field tapped: the on-screen keyboard opens. State wifi-chosen has sample network names; do not use
    # wifi-bench-keys for a picture, it lists the real networks around the bench PC.
    "sim-setup-wifi-typing": (["open alz_setup_wifi_gen /", "wait 2000", "os tap 750 250", "wait 1500"],
                              {"ALZ_SIM_STATE": "wifi-chosen"}),
}


def console_shot(sim, out, name):
    import queue
    import threading
    steps, extra = CONSOLE_SHOTS[name]
    raw, flow = os.path.join(out, name + ".raw"), os.path.join(out, name + ".flow")
    open(flow, "w").write("")
    env = dict(os.environ, **BASE_ENV, **extra, ALZ_SIM_LEAK_FLOW=flow)
    p = subprocess.Popen([sim, "--console", "--light"], cwd=os.path.dirname(sim), env=env, stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
    q = queue.Queue()
    threading.Thread(target=lambda: [q.put(ln) for ln in p.stdout], daemon=True).start()
    texts = []

    def wait_for(pred, secs=40):
        end = time.time() + secs
        while time.time() < end:
            try:
                ln = q.get(timeout=0.5)
            except queue.Empty:
                continue
            if " text=" in ln and ln.startswith("SIM|"):
                texts.append(ln.split(" text=", 1)[1].strip().strip('"'))
            if pred(ln):
                return ln
        raise RuntimeError("no answer from the simulator")

    def cmd(c):
        p.stdin.write(c + "\n")
        p.stdin.flush()
        wait_for(lambda ln: ln.startswith("SIM|console done"))

    try:
        wait_for(lambda ln: ln.startswith("SIM|console ready"))
        cmd("wait 3000")
        if steps[0].startswith("open "):      # plain console commands
            for c in steps:
                cmd(c)
        else:                                  # leak flow steps
            cmd("open alz_home_gen /")
            cmd("wait 1500")
            for i, st in enumerate(steps, 1):
                open(flow, "w").write("%d-%s\n" % (i, st))
                wait_for(lambda ln: "leak_flow step=" + st + " " in ln)
                cmd("wait 1500")
            cmd("wait 1500")
        cmd("os shot save " + raw)
        cmd("quit")
    except RuntimeError as e:
        p.kill()
        print("  FAIL", name, e)
        return False
    finally:
        os.remove(flow)
    raw_to_png(raw, os.path.join(out, name + ".png"))
    scrub(name, os.path.join(out, name + ".png"))
    os.remove(raw)
    bad = leaks(texts)
    if bad:
        print("  BAD ", name, "shows", ", ".join(bad))
        return False
    print("  ok  ", name)
    return True


def shoot(sim, out, name):
    if name in CONSOLE_SHOTS:
        return console_shot(sim, out, name)
    args, extra = SHOTS[name]
    raw = os.path.join(out, name + ".raw")
    env = dict(os.environ, **BASE_ENV)
    env.update({k: v for k, v in extra.items() if v != ""})
    env["ALZ_SIM_TEXTS"] = "1"   # the on-screen texts, for the FORBIDDEN check (and ALZ_SIM_SCROLL_TO runs there)
    r = subprocess.run([sim, "--shot", raw, "--light", "--layout"] + args, capture_output=True, text=True, timeout=120,
                       cwd=os.path.dirname(sim), env=env)
    if r.returncode != 0 or not os.path.exists(raw):
        print("  FAIL", name, "rc=%d" % r.returncode, (r.stderr or r.stdout)[-300:].replace("\n", " | "))
        return False
    texts = [ln.split(" text=", 1)[1] for ln in r.stdout.splitlines() if ln.startswith("SIM|alz_text") and " text=" in ln]
    open(os.path.join(out, name + ".txt"), "w").write("\n".join(texts) + "\n")
    # the painted objects' boxes, for figures.toml marks by text (annotate.py): x, y, w, h, filled (a background or a
    # border: a button, a card), text (empty for a box without text)
    boxes = []
    for ln in r.stdout.splitlines():
        m = LAYOUT.match(ln)
        if m and m["paint"] == "1":
            filled = "1" if (m["bga"] != "0" or m["bw"] != "0") else "0"
            boxes.append("\t".join((m["x"], m["y"], m["w"], m["h"], filled, m["txt"])))
    boxes = [b.replace("\tNubeiO", "\tHome-WiFi") for b in redact(boxes)]   # the simulator's status bar: a site's Wi-Fi name
    open(os.path.join(out, name + ".tsv"), "w").write("\n".join(boxes) + "\n")
    texts += [b.split("\t", 5)[5] for b in boxes if b.split("\t", 5)[5]]   # the settings pages print no SIM|alz_text: check their labels too
    bad = leaks(texts)
    raw_to_png(raw, os.path.join(out, name + ".png"))
    scrub(name, os.path.join(out, name + ".png"))
    os.remove(raw)
    if bad:
        print("  BAD ", name, "shows", ", ".join(bad))
        return False
    print("  ok  ", name)
    return True


def main():
    sim, out = os.path.abspath(sys.argv[1]), sys.argv[2]
    os.makedirs(out, exist_ok=True)
    names = sys.argv[3:] or list(SHOTS) + list(CONSOLE_SHOTS)
    bad = [n for n in names if not shoot(sim, out, n)]
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
