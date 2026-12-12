# Floconnex guides: baseline review notes

Not a site page: kept at the repo root, outside `docs/`. Guides: `docs/Floconnex/`.

Baseline written 2026-12-12 from the Allianz pre-PoC guides v0.2 (branch `insurance-allianz`, commit `ae2c815`),
checked against `origin/main` of allianz-dashboard-lcd-firmware (`503778d5`), allianz-home-app (`2de3a4ed`)
and allianz-home-backend (`dd1d141`).

## Audience

| Guide | Reader |
|---|---|
| Floconnex Installer Guide | Both: a household installing a ready-paired kit, and a professional installer (sections marked **Installer only**) |
| Floconnex User Guide | The household. The phone app is documented here only: the app is for the household |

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
| TBC-11 | User | Create-account screenshot from the release app | App |
| TBC-16 | Installer | Recommended maximum radio distance panel to devices | FW / HW |
| TBC-17 | Installer | LoRa channel plan per region | FW |
| TBC-18 | Installer | Screenshots: Installer access QR, Add device steps | FW (os shot) |
| TBC-19 | Installer | Plumbing Fitment Guide: separate guide, appendix, or dropped | PO |
| TBC-20 | Both | Installer hand-over flow (app Installer mode, "I have a handover code", access Off / 14 / 90 days) | App / PO |
| TBC-21 | User | Who replaces batteries, and how | Product |

## Not documented on purpose

- Technician / debug PIN and the hidden 5-tap entry in About: service-only, not for a public guide.
- Remote support: not covered in the baseline.
- App solar screens (Energy, *Solar feed-in* in Rates): product decision is consumption only; app still shows solar rows. Flag to app team.

## Inconsistencies found in the code/docs (for the owning teams)

- App `strings.xml:201` "not an Floconnex Home panel code" (typo "an").
- App `strings.xml:234` points to panel path "Settings › Account › Linked phones › Link a phone", which does not exist on the panel.
- FW manual `steps/15` (MT-ALZPNL-323) still says "Allianz Home app"; Help & support / Privacy QR codes reportedly still point to allianz.com (MT-ALZPNL-212/213).
- FW manual `steps/02` (MT-ALZPNL-044), backend `FAQ.md:441` and `MULTI-USER.md:20` say the home location is set in the app; code says panel only.
- Link screen shows "Code expires in 04:50" next to "New code every 10 min" (known issue K4).

## Screenshots

All images are carried over from v0.2 and are **placeholders**: they show the old Allianz brand, sample data,
and app screens from Figma. Recapture every panel image from the "latest" firmware (light theme) and every app
image from the release app before publishing.
