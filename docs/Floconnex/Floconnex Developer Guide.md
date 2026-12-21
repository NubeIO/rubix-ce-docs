---
sidebar_position: 3
---

# Floconnex Developer Guide

This guide is for developers and bench testers who work with a Floconnex tester kit on a Linux PC. It lists the commands you use most, in one place: the tools in the kit, the panel's USB console, flashing a panel, the phone app over `adb`, and the read-only checks on the PoC backend.

The step-by-step guides for each tool stay in the kit. This guide names them. For using the app and the panel as a home owner, see the Floconnex User Guide.

Windows: every tool also has a `.cmd` launcher next to the `.sh` one. See each tool's README.

## At a glance

<div class="glance">

1. **Set** the kit folder once in each terminal.
2. **Open** LCD Remote to see and drive a panel.
3. **Use** the panel console for status, LoRa and devices.
4. **Flash** a panel with `flash.sh`.
5. **Provision** a blank panel with the Panel Provisioner.
6. **Install** the phone app with `adb`.
7. **Keep** secrets in `secrets/` and nowhere else.

</div>

# 1. Set the kit folder once

Every command below starts from the kit folder. Set it once in each terminal:

```bash
export KIT=~/v19-test/allianz-tester-kit-20261218-v10.19   # your unzipped kit
cd "$KIT"
cat VERSION.txt                                              # which kit this is
```

For a newer kit, only change the folder name, for example `allianz-tester-kit-<date>-v10.20`.

# 2. Quick reference

| What | Command (from `$KIT`) |
|---|---|
| LCD Remote: live screen, console, logs, LoRa simulator, flasher | `tools/lcd-remote/run-lcd-remote.sh` |
| Panel Provisioner (app) | `tools/panel-provisioner/run.sh` |
| Panel Provisioner, one panel, no window | `tools/panel-provisioner/run.sh --provision <MAC>` |
| Release console: build, flash, OTA publish | `tools/release-console/release-console.sh` |
| Flash a panel, keep its setup | `releases/2-lcd-panel/flash.sh /dev/ttyACM0` |
| Flash a blank panel (wipes it) | `releases/2-lcd-panel/flash.sh blank /dev/ttyACM0` |
| Install the phone app over the old one | `adb install -r releases/1-mobile-app-user/<apk>` |
| Find the panel's USB port | `ls -l /dev/serial/by-id/` |
| Check the PoC backend is up | `curl -s -o /dev/null -w '%{http_code}\n' https://allianz-home-poc.nube-iiot.com/health` |
| Check the kit files | `sha256sum -c SHA256SUMS.txt` |

# 3. LCD Remote

LCD Remote shows a panel's live screen and drives it. It also has the panel console, the logs, the LoRa simulator and the panel flasher. Full guide, in the kit: `tools/lcd-remote/README-holi-lcd-remote.md`.

```bash
cd "$KIT"
tools/lcd-remote/run-lcd-remote.sh
```

The app finds the panels on the network. Pick one and press **Connect**.

The console password of each bench panel is in `secrets/lcd-console-pw-<mac>.txt`, and the start screen fills it in for you. `LCD_SECRETS_DIR` points elsewhere if your secrets live outside the kit:

```bash
LCD_SECRETS_DIR=/path/to/secrets tools/lcd-remote/run-lcd-remote.sh
```

Views worth knowing:

| View | Use it for |
|---|---|
| Screen | Watch and tap the live screen, and save a PNG. |
| Console | Send any `os ...` command (section 5). |
| Logs | Follow the panel log. |
| LoRa simulator (Ctrl+7) | Send fake leak, meter or valve packets; no real device needed. |
| Panel Flasher | Flash over the USB cable. |

Development views (screen, frame stats, tap) need the panel's dev tools. LCD Remote turns them on for 30 minutes by itself (`os devtools on 30`). A release image does not carry them and answers `compiled_out`.

# 4. Panel USB console (without LCD Remote)

Find the panel's port:

```bash
ls -l /dev/serial/by-id/
# usb-Espressif_USB_JTAG_serial_debug_unit_<MAC>-if00 -> ../../ttyACM0
```

Open it with Python's serial terminal:

```bash
python3 -m serial.tools.miniterm /dev/ttyACM0 115200
```

<div class="callout-warning">

**Warning:** Do not use a tool that toggles DTR/RTS on open (some picocom setups do). On these boards that can reset the panel. The plain `miniterm` open is safe.

</div>

- Close the console before you flash or provision. Only one program can hold the port at a time.
- Read the console password from `secrets/lcd-console-pw-<mac>.txt` when the panel asks for it. Never paste it into a chat, a ticket or a log.

# 5. Panel console commands you use most

Type them in the LCD Remote **Console** view or in `miniterm`.

| Command | What it does |
|---|---|
| `os status` | Version, network, link and health in one block. |
| `os wifi state` | Wi-Fi state and IP. |
| `os tz` | The panel's time zone and local time. |
| `os lora channel` | The LoRa channel (CH1..CH5) and its frequency. |
| `os dev list` | The panel's devices (address, kind, name, last heard). |
| `os lora sim <addr> leak wet` / `leak dry` | Pretend a leak sensor is wet or dry. |
| `os lora sim <addr> meter <n>` | Send a meter total. |
| `os lora sim <addr> valve 100` | Pretend the valve reports open (0 = closed). |
| `os lora sim <addr> silent` / `resume` | Stop or restart a simulated device's reports (test offline). |
| `os leak rule list` | The leak rules (auto-close and so on). |
| `os support status` | Remote support state. |
| `os ota` | OTA state and the offered version. |
| `os devtools on 30` / `os devtools off` | Turn the development commands on for 30 minutes, or off. |
| `os shot` | Screenshot (dev tools on). |
| `os lock` / `os unlock` | Lock or unlock the screen. |
| `os restart` | Restart the panel. |

LoRa addresses are 8 hex characters with `C0` as the 3rd and 4th characters, like `05C06DD6`.

<div class="callout-info">

**Note:** `os lora sim` is a development command. It is in the `dev-lora` images of the kit, not in `release` images.

</div>

# 6. Flash a panel

Full guide, in the kit: `releases/2-lcd-panel/README.md`.

```bash
cd "$KIT/releases/2-lcd-panel"
./flash.sh /dev/ttyACM0          # Path B: update, keeps Wi-Fi, certificate and pairing
./flash.sh blank /dev/ttyACM0    # Path A: blank board, wipes everything, type YES
```

- Always pass the port when more than one panel is plugged in.
- Only flash a board that has the LoRa antenna fitted.
- The first run installs esptool into `~/.allianz-flash-venv` and needs internet.

# 7. Panel Provisioner

The Panel Provisioner gives a blank panel its cloud identity. Full guide, in the kit: `tools/panel-provisioner/README.md`.

```bash
cd "$KIT/tools/panel-provisioner"
./run.sh                               # the app
./run.sh --provision <MAC> --check     # read-only check of one panel
./run.sh --provision <MAC>             # provision one panel, no window
./run.sh --provision <MAC> --force     # provision again
./run.sh --reset-secrets               # copy the kit secrets into the tool's data folder again
```

Version notes:

- **0.3.5 and later:** "The CA knows this panel, but this PC does not hold its key" no longer stops the run. The tool resets the key at the CA and shows a toast.
- **0.3.6 and later:** the tool no longer reports its own USB port as "Port busy".
- The v10.19 kit has 0.3.4. Use a 0.3.6 build until the v10.20 kit.

# 8. Phone app (adb)

Package: `io.nubeio.allianzhome`.

```bash
adb devices -l      # the phone is listed as "device", not "unauthorized"
adb install -r "$KIT"/releases/1-mobile-app-user/*.apk    # keeps the login
adb shell dumpsys package io.nubeio.allianzhome | grep -E 'versionCode|versionName'
adb logcat --pid="$(adb shell pidof io.nubeio.allianzhome)"   # the app's log only
adb shell pm clear io.nubeio.allianzhome     # sign out and clear data
adb uninstall io.nubeio.allianzhome          # before a differently signed build
```

With more than one phone plugged in, add `-s <serial>` from `adb devices`.

- The kit APK is debug-signed with the same key as the earlier kits, so `install -r` keeps the login.
- A Play Store or differently signed build must be uninstalled first.
- The app's household devices feature (Add a device, Rooms, Panels, LoRa channel) must be on in the APK you test. It is on by default from 0.10.20. A v10.19 APK with it on: `floconnex-home-live-poc-push-0ecb2693-household-434.apk`. For these screens, see the Floconnex User Guide, sections 7 and 8.

# 9. Release console

The release console builds, collects, flashes and publishes OTA. Full guides, in the kit: `docs/Release-Console-Tool-UserManual.md` and `docs/OTA-GUIDE.md`.

```bash
cd "$KIT/tools/release-console"
./release-console.sh                      # opens http://127.0.0.1:8765
./release-console.sh --no-browser --port 8790
```

Publishing to the PoC OTA server is for the release owner only.

# 10. PoC backend (read only)

| Check | Command |
|---|---|
| Health | `curl -s https://allianz-home-poc.nube-iiot.com/health` |
| The app's API base | `https://allianz-home-poc.nube-iiot.com/` |

Do not deploy, migrate or write to the PoC database from a test PC. Deploys and OTA go through the release owner.

# 11. Secrets and safety

<div class="callout-warning">

**Warning:** Never paste a secret into a chat, an issue, a screenshot or a log.

</div>

- `secrets/` holds the bench panels' console passwords and the provisioner secrets. Keep the folder on the bench PC.
- Panel logs (`*.raw`) can contain the console password. Scan them before you attach them anywhere.
- Test accounts and their passwords are not stored in the kit.
- A real household's home is read only on a test PC: no valve commands, no alert acknowledgements, no settings changes.

# 12. Troubleshooting

| You see | Do this |
|---|---|
| "Another program is using the USB port" | Close `miniterm`, LCD Remote's USB console or the flasher, then retry. If it names the Provisioner itself, use Provisioner 0.3.6. |
| The log line `devtools off verb=...` | `os devtools on 30`, or let LCD Remote do it. |
| `compiled_out` for `os lora sim` | The panel runs a `release` image. Flash the kit's `dev-lora` image (section 6). |
| `adb: device unauthorized` | Unlock the phone and accept the USB debugging prompt. |
| `INSTALL_FAILED_UPDATE_INCOMPATIBLE` | The installed app has another signature. `adb uninstall io.nubeio.allianzhome`, then install again (you lose the login). |
| No panel in LCD Remote's list | Same network? Try the panel's IP from `os wifi state`, or use the USB console. |
| Settings has no Add a device | The APK was built without household devices. Use a build with it on (section 8). |
