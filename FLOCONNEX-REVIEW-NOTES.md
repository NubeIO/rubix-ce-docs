# Floconnex guides: baseline review notes

Not a site page: kept at the repo root, outside `docs/`. Guides: `docs/Floconnex/`.

Baseline written 2026-12-12 from the Allianz pre-PoC guides v0.2 (branch `insurance-allianz`, commit `ae2c815`),
checked against `origin/main` of allianz-dashboard-lcd-firmware (`503778d5`), allianz-home-app (`2de3a4ed`)
and allianz-home-backend (`dd1d141`).

## Audience

| Guide | Reader |
|---|---|
| Floconnex Installer Guide | **Installer set.** Both a household installing a ready-paired kit and a professional installer (sections marked **Installer only**). Covers the panel and the **Floconnex Installer** app (`NubeIO/allianz-installer-app`, applicationId `io.nube.floconnex.installer`, origin/main `0a5a37d`) |
| Floconnex User Guide | **Household set.** Covers the panel and the household's **Floconnex** app (`NubeIO/allianz-home-app`; launcher name "Floconnex", in-app name "Floconnex Home") |

## Changed from v0.2 (because the product changed)

| Topic | v0.2 said | Baseline says | Source |
|---|---|---|---|
| Brand | Allianz Home | Floconnex (panel, guides); app launcher name "Floconnex", in-app text "Floconnex Home" | FW `AllianzManifest.cpp:17`, app `strings.xml:3` |
| Leak auto-close | Valve closes by itself | **Off by default** (alert only); installer turns on *Close valves automatically* in Leak protection; valves never reopen by themselves | FW `LeakProtection.hpp`, MT-ALZPNL-067 |
| Alarm tone | Panel sounds an alarm tone | **No speaker**, no sound | SDK `AcLcd7V2.hpp:28` (`AudioCodec::None`) |
| Account | Username only, no email | Your name, Username, Email, Password + 6-digit email code | app MT-APP-AUTH-003 |
| Home location | Typed in the app (City) | Set on the panel only; app shows it read-only | app D-APP-054 |
| Platform | Android APK only | App name/store links left TBC (iOS builds exist on TestFlight) | app `docs/IOS-BUILD.md` |
| Installer tasks | Not covered (kit pre-paired) | LoRa frequency via Installer app, Add device, Leak protection, Software update, hand-over | FW MAN steps 03, 07, 11; SDK FEAT-OTA-002 |
| Trial framing | "Pre-PoC trial" callouts everywhere | Neutral product wording; trial notes removed | PO request |

## Open items (TBC) to resolve before "latest"

| ID | Guide | Needs | Who |
|---|---|---|---|
| TBC-01 | Installer | Photo of the full kit contents; final box list (leak sensor count) | Hardware |
| TBC-02 | Installer | Supported Wi-Fi bands (code shows 2.4 and 5 GHz in Settings; nothing says 5 GHz unsupported) | FW / HW |
| TBC-03 | Installer | Wall mount or desk stand | Product |
| TBC-04 | Both | Store links / APK and QR for Floconnex Home and the Floconnex Installer app | App |
| TBC-06..08 | Installer | Fitting photos and method: water meter sensor, optical sensor, leak sensor orientation | Hardware |
| TBC-09 | Installer | How the valve is switched on | Valve FW / HW |
| TBC-10 | Both | Support contact (name, email, phone, hours) | PO |
| TBC-16 | Installer | Recommended maximum radio distance panel to devices | FW / HW |
| TBC-17 | Installer | LoRa channel plan per region | FW |
| TBC-19 | Installer | Plumbing Fitment Guide: separate guide, appendix, or dropped | PO |
| TBC-20 | Both | Installer hand-over flow (app Installer mode, "I have a handover code", access Off / 14 / 90 days) | App / PO |
| TBC-21 | User | Who replaces batteries, and how | Product |
| TBC-22 | Both (back page) | Trademark owner line for Floconnex | PO |
| TBC-27 | User | Number and wording of the emergency line the app's "Call Floconnex 24/7 emergency" button dials | PO |
| TBC-24 | Installer | How the installer gets each panel's installer password (the QR carries it only while the panel has its default password; the Installer app cannot change it) | FW / PO |

## Not documented on purpose

- Technician / debug PIN and the hidden 5-tap entry in About: service-only, not for a public guide.
- Remote support: not covered in the baseline.
- App solar screens (Energy, *Solar feed-in* in Rates): product decision is consumption only; app still shows solar rows. Flag to app team.

## Inconsistencies found in the code/docs (for the owning teams)

- App `strings.xml:201` "not an Floconnex Home panel code" (typo "an").
- App `strings.xml:234` points to panel path "Settings › Account › Linked phones › Link a phone", which does not exist on the panel.
- FW manual `steps/15` (MT-ALZPNL-323) still says "Allianz Home app"; Help & support / Privacy QR codes reportedly still point to allianz.com (MT-ALZPNL-212/213).
- FW manual `steps/02` (MT-ALZPNL-044), backend `FAQ.md:441` and `MULTI-USER.md:20` say the home location is set in the app; code says panel only.
- Installer app finds panels by mDNS: phone and panel must be on the same network, otherwise re-scan the panel QR. **Planned (operator, 2026-12-12):** the panel will open its own access point for the installer, removing the network dependency; the guide carries a "Coming soon" note to update then.
- Installer app has no region selector: the LoRa plan is fixed CH1..CH5 = 919.0..920.6 MHz (AU915 band). Confirm for non-AU sites.
- Link screen shows "Code expires in 04:50" next to "New code every 10 min" (known issue K4).
- Panel *Installer access* screen still says "Open **Allianz** Installer on your phone" (visible in `img/lcd/fx-installer-access.png`).

## Outputs

| Output | Where | Build |
|---|---|---|
| Website pages | `docs/Floconnex/*.md` (Docusaurus) | `yarn build` |
| PDF A4 + A5 | `docs/Floconnex/pdfs/` | `docs/Floconnex/pdf-toolkit/build.sh --a4 --toc` and `--a5 --toc` |
| DOCX A4 + A5 | `docs/Floconnex/docx/` | `docs/Floconnex/pdf-toolkit/build-docx.sh` |

Toolkit: copy of the Zoneconnex `pdf-toolkit` (doc-engine 1.0.0, unchanged) plus `floconnex-skin.css`,
`project.toml` and the `docx/` scripts. DOCX has no Contents page (a Word TOC is a field Word asks to update).

## Writing style (2026-12-12)

Picture-led, after the tester kit's Remote Support manual: every task is a **Step**; each picture carries **red numbered
callouts**, and the legend under it reads *Figure N: title.* 1 = ..., 2 = ...; the numbered steps under the picture point at
the callouts, "(1)". Short sentences, Floconnex basic features only: no SDK, console, RSSI/SNR or remote-support detail.

Callouts: `docs/Floconnex/pdf-toolkit/annotate/annotate.py` draws them from `annotate/figures.toml` (positions in source
pixels). Originals stay in `img/orig/`, annotated copies go to `img/fig/`. After a new screenshot: replace the original, check
the positions (`annotate.py img --grid SRC OUT` writes a 50 px grid), re-run `annotate.py img`, then rebuild PDF and DOCX.

## Navigation flows (2026-12-12)

Every path to a screen is written as a flow (**Home › Settings › …**) and each step of it has a picture with the control
numbered: Home's gear, Settings (first screen, then swipe up), the row. Each guide opens its panel part with a map of the paths.

Panel pictures from the **firmware simulator** (`lcd-os-sim`, firmware origin/main 503778d5 + SDK d66911d8, Floconnex
brand, light theme): `img/orig/lcd/sim-*.png`, captured with `pdf-toolkit/annotate/sim_shots.py` (one entry per picture:
screen, `ALZ_SIM_STATE`, part to scroll to). They replace TBC-25 (Time zone) and TBC-26 (Leak protection) and add the
panel's own add-device steps, System configuration, Water devices, Installer access (first setup and from Settings), Finish
setting up, and the battery banners. The default installer password is masked in every picture (`masks` in figures.toml).

## Delivery flow and app pictures (2026-12-12, later)

- **Factory delivery** (from the Floconnex coordinator session, kit v10.11 docs `02-first-run.md`, `11-installer-qr.md`,
  `OTA-GUIDE.md`): panels ship provisioned; after Welcome > Wi-Fi > Time zone the panel stays on **Finish setting up this
  panel** (Continue to Home; Home bar "Setup not finished · Tap to see") until the installer sets the radio frequency and adds
  the devices. Link to the app is done by the household afterwards (Home bar *Not linked yet*, or Settings > Link this panel).
  Installer Guide section 4.4 and Step 9 follow this. Simulator state `ready-prov` = this screen.
- **Software update** (was TBC-28): Settings > About this panel > Check for updates > Download and install; the screen is dark
  3 to 10 minutes; Roll back only when support asks. Both guides.
- **Floconnex Installer app pictures** (was TBC-18): emulator `installer-e2e`, debug APK from tester kit v10.9
  (`floconnex-installer-debug-7806580b.apk`), Demo data on, light theme. The app header ("Installer mode · demo") and the phone
  status bar are cropped off; the word "(demo)" on Verified is blanked (`crop` / `blanks` in figures.toml). Originals in
  `img/orig/app/inst-*.png`. Recapture from the release build for "latest".

## Screenshots

Taken from the firmware and app evidence after the Floconnex rename (2026-12-10/11), named `fx-*.png`:
splash, setup welcome, link to the app, linked, installer access, home, standby, valve closed, settings;
app welcome, create account, leak detected.

Still **placeholders from v0.2** (now under `img/orig/`) (old Allianz rail logo, sample data, or Figma): `lcd/light-03-water.png`,
`lcd/light-16-system-config.png`, `lcd/light-19-water-devices.png`, `lcd/leak-toast-real.png`,
`lcd/toast-icon-warn-light.png`, `lcd/sim-*` (Wi-Fi), `app/A5-allow-alerts.png`, `app/03-step2-link.png` (dark theme),
`app/B1-home.png`, `app/C2-close-valve-sheet.png`. Recapture all of them from the "latest" firmware and app.
