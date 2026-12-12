#!/usr/bin/env python3
"""
sim_shots.py: capture the wall-panel pictures of the Floconnex guides from the
firmware simulator (allianz-dashboard-lcd-firmware, `lcd-os-sim`).

The simulator draws the same generated screens as the panel and writes the
frame (RGB565, 1024 x 600) with --shot. Each entry below is one picture:
the screen, the simulator state (ALZ_SIM_STATE) and, where the control sits
low on a scrolling page, the part to scroll into view (ALZ_SIM_SCROLL_TO).

Build the simulator first (firmware repo, see scripts/codegen-sim.py build()):
    cmake -S sdk/firmware/sim -B build-sim-alz -DLCD_PROJECT_DIR=$PWD \
          -DLCD_PRODUCT_DIR=$PWD/vendor/nube/allianz/product -DLCD_SIM_PRODUCT_CODEGEN=ON -DALZ_SIM_DEMO_DATA=1 \
          -DCMAKE_C_FLAGS="-DLV_USE_QRCODE=1 -DLV_USE_RLE=1 -DLV_BIN_DECODER_RAM_LOAD=1" (same CXX flags)
    cmake --build build-sim-alz -j8

Usage:
    sim_shots.py SIM_BINARY OUT_DIR [name ...]
"""
import os
import struct
import subprocess
import sys

from PIL import Image

W, H = 1024, 600

# name: (screen, state, scroll-to part, extra env)
SHOTS = {
    "sim-setup-welcome":     ("setup_welcome", "", "", {}),
    "sim-setup-wifi-list":   ("setup_wifi", "wifi-list", "", {}),
    "sim-setup-wifi-chosen": ("setup_wifi", "wifi-chosen", "", {}),
    "sim-setup-wifi-joined": ("setup_wifi", "wifi-joined", "", {}),
    "sim-setup-zone":        ("setup_zone", "", "", {}),
    "sim-setup-zone-picker": ("setup_zone", "zone-picker", "", {}),
    "sim-link-app":          ("link_app", "link-online", "", {}),
    "sim-link-setup":        ("link_app", "link-online", "", {"ALZ_SIM_SETUP": "1"}),
    "sim-linked":            ("linked", "linked-named", "", {}),
    "sim-setup-ready-freq":  ("setup_ready", "ready-prov", "", {}),
    "sim-setup-lock":        ("setup_lock", "boot-unprov", "", {}),
    "sim-home":              ("home", "", "", {}),
    "sim-home-battery-low":  ("home", "banner-battery-low", "", {}),
    "sim-home-battery-crit": ("home", "banner-battery-critical", "", {}),
    "sim-settings-top":      ("settings", "linked-named", "", {}),
    "sim-settings-installer":("settings", "linked-named", "row_installer_qr", {}),
    "sim-installer-qr":      ("installer_qr", "iqr-default", "", {}),
    "sim-installer-qr-set":  ("installer_qr", "iqr-stored", "", {}),
    "sim-installer-qr-setup":("installer_qr", "iqr-setup-default", "", {}),
    "sim-systemconfig":      ("systemconfig", "", "", {}),
    "sim-water-details":     ("systemconfig", "device-details-water", "", {"ALZ_SIM_DETAILS_LIVE": "1", "ALZ_SIM_VALVES": "1", "ALZ_SIM_DEVICES": "3"}),
    "sim-water-devices":     ("systemconfig", "device-devices", "", {"ALZ_SIM_DEVICES": "3"}),
    "sim-leak-protection":   ("systemconfig", "device-leak", "", {"ALZ_SIM_VALVES": "1", "ALZ_SIM_LEAK_PROT": "on"}),
    "sim-add-kind":          ("systemconfig", "device-add-kind", "", {}),
    "sim-add-address":       ("systemconfig", "device-add-address", "", {}),
    "sim-add-key":           ("systemconfig", "device-add-key", "", {}),
    "sim-add-name":          ("systemconfig", "device-add-name", "", {}),
    "sim-add-review":        ("systemconfig", "device-add-review", "", {}),
    "sim-water":             ("water", "", "", {}),
    "sim-factory-reset":     ("factory_reset", "reset-ready", "", {}),
}


def raw_to_png(raw, png):
    data = open(raw, "rb").read()
    px = struct.unpack("<%dH" % (W * H), data[: W * H * 2])
    img = Image.new("RGB", (W, H))
    img.putdata([(((v >> 11) & 31) * 255 // 31, ((v >> 5) & 63) * 255 // 63, (v & 31) * 255 // 31) for v in px])
    img.save(png)


def shoot(sim, out, name):
    screen, state, scroll, extra = SHOTS[name]
    raw = os.path.join(out, name + ".raw")
    env = dict(os.environ, ALZ_SIM_STATE=state, **extra)
    if scroll:
        env["ALZ_SIM_SCROLL_TO"] = scroll
        env["ALZ_SIM_TEXTS"] = "1"   # the scroll runs where the texts are printed (ActiveProductSim printTexts)
    r = subprocess.run([sim, "--shot", raw, "--light", "--open", "alz_%s_gen" % screen, "/"], capture_output=True, text=True,
                       timeout=120, cwd=os.path.dirname(sim), env=env)
    if r.returncode != 0 or not os.path.exists(raw):
        print("  FAIL", name, "rc=%d" % r.returncode, (r.stderr or r.stdout)[-300:].replace("\n", " | "))
        return False
    raw_to_png(raw, os.path.join(out, name + ".png"))
    os.remove(raw)
    print("  ok  ", name)
    return True


def main():
    sim, out = os.path.abspath(sys.argv[1]), sys.argv[2]
    os.makedirs(out, exist_ok=True)
    names = sys.argv[3:] or list(SHOTS)
    bad = [n for n in names if not shoot(sim, out, n)]
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
