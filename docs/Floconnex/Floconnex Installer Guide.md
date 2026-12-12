---
sidebar_position: 1
---

# Floconnex Installer Guide

This guide takes a Floconnex kit from a closed box to a working, protected home. It is written for two readers:

| You are | What to read |
|---|---|
| **A household installing a kit that came ready-paired** | Every section **except** the ones marked **Installer only**. Your kit's sensors and valve already know your wall panel. |
| **A professional installer** | Every section, including the **Installer only** ones (radio setup, adding devices, leak protection, software update and hand-over). |

When the panel is set up, the household continues with the *Floconnex User Guide*: installing the **Floconnex Home** app, linking the panel and everyday use.

<div class="callout-info">

**Screens may differ slightly.** Floconnex software is updated over time. If a screen looks a little different from this guide, carry on, and tell us about it (see *Getting help*).

</div>

# 1. What is in the box

| Item | Qty | What it does |
|---|---|---|
| Floconnex wall panel (touch screen) | 1 | Shows the home's water, energy and alerts. It talks to every sensor and the valve by radio (LoRa®), and connects the home to the Floconnex Home app over Wi-Fi. |
| USB power adaptor and cable | 1 | Powers the wall panel from a normal power point. |
| Water meter sensor | 1 | Fits to the water meter and counts the water the home uses. |
| Electricity meter sensor (optical) | 1 | Sits on the electricity meter and reads its flashing light to measure energy use. |
| Leak sensor | 1 or more | Lies on the floor where a leak is likely and raises the alarm when it gets wet. |
| Shut-off valve | 1 | Closes the water supply when told to by the panel or the app. |

> [Photo of the full kit contents: TBC-01]

<div class="callout-warning">

Check that everything in the table is in the box before you start. If something is missing, contact support before you go on.

</div>

# 2. Before you start

You will need:

- The household's **Wi-Fi name and password** [TBC-02: supported Wi-Fi bands].
- A **power point** near where the wall panel will sit.
- Access to the **water meter** and the **electricity meter**.
- **Installer only:** a phone with the **Floconnex Installer** app, signed in with your installer account [TBC-04: where installers get the app].

<div class="callout-danger">

Connecting the shut-off valve to the water supply is **plumbing work**. Only a licensed plumber may do it. Everything else in this guide needs no tools and no tradesperson.

</div>

# 3. Place and power the wall panel

1. Choose a spot for the panel:
    - indoors, near a power point, out of direct sunlight;
    - in a room the household passes often (kitchen, hallway or living room), so alerts are seen;
    - within good Wi-Fi range. As a check, a phone should show at least two Wi-Fi bars there;
    - within radio range of the sensors and the valve [TBC-16: recommended maximum distance].
2. Mount or stand the panel [TBC-03: wall mount or desk stand].
3. Plug the USB cable into the panel and the adaptor, plug the adaptor into the power point and switch it on.
4. The panel starts and shows the Floconnex logo for a few seconds.

![max800px](img/lcd/fx-splash.png)

<div class="callout-warning">

The panel has no battery. Without power it cannot raise a leak alert or close the valve. Keep it plugged in and switched on at all times.

</div>

# 4. First-time setup on the panel

The first time it starts, the panel opens a short setup of **4 steps**. It takes about two minutes.

<div class="callout-info">

If the panel shows **Almost ready** instead, it has not been prepared for the cloud yet. Contact support and give the **Panel ID** on the screen.

</div>

## 4.1 Welcome (step 1 of 4)

On **Welcome to Floconnex Home**, tap **Start**.

![max800px](img/lcd/fx-setup-welcome.png)

## 4.2 Wi-Fi (step 2 of 4)

1. Under **Choose your home network**, tap the home network. The strongest networks are at the top.

![max800px](img/lcd/sim-list-light.png)

2. Tap the **Password** field. A keyboard opens. Type the Wi-Fi password, then tap **Join**.

![max800px](img/lcd/sim-bench-keys-light.png)

3. Wait until the panel shows **Connected**. This can take up to a minute. Tap **Continue**.

![max800px](img/lcd/sim-joined-light.png)

| If the panel says | Do this |
|---|---|
| *Wrong password. Try again.* | Type the password again. Check upper and lower case. |
| *Network not available.* | Move the panel closer to the router, or pick another network. |
| *Connected, but the internet is not reachable.* | Check that the internet works on another device. Restart the router if needed. |
| *No networks found.* | Tap **Rescan**. |

You can also tap **Set up later** and join Wi-Fi afterwards from **Settings › Wi-Fi**. Without Wi-Fi the panel still detects leaks, but nobody gets alerts on their phone.

## 4.3 Time zone (step 3 of 4)

The panel starts on **Sydney**. Check the time zone and the local time:

- If they are right, tap **Confirm**.
- Otherwise tap **Change**, pick the city, then **Confirm**.

The home uses this time zone once the app is linked.

## 4.4 Link to the app (step 4 of 4)

The panel shows **Your code**: a **6-digit code** and a QR code. This is how the household links the panel to their Floconnex Home app.

![max800px](img/lcd/fx-link-to-app.png)

- **Household installing the kit yourself:** leave the panel on this screen and follow *Get started with the app* in the *Floconnex User Guide*. Then come back to section 6.
- **Professional installer:** tap **Set up later**. The household links the panel at hand-over (section 10).

<div class="callout-info">

A new code appears every **10 minutes**. Always type the code that is on the screen **now**. The screen can be opened again later from **Settings › Home**.

</div>

# 5. Installer only: radio and devices

Skip this section if your kit came ready-paired.

## 5.1 Set the LoRa radio frequency

The panel's radio frequency is set once, with the Floconnex Installer app. Until it is set, the panel shows **Ask your installer to set the LoRa frequency** when a device is added.

1. On the panel, open **Settings › Installer access**. The panel shows **Scan with the Installer app**: a QR code and the **Panel ID**.
2. In the Floconnex Installer app, scan the QR code.
3. Open **LoRa**, then **Change channel**, and pick the channel for the region [TBC-17: channel plan for Australia].
4. On the panel, tap **Close**.

![max800px](img/lcd/fx-installer-access.png)

## 5.2 Add the devices

Repeat for each sensor and the valve. A panel takes up to **12 devices**, of which up to **4 valves**.

1. On the panel, open **Settings › System configuration**, then **Water** (leak sensor, water meter, valve) or **Electrical** (electricity meter).
2. Tap **Add device** and choose what you are adding:

| On the panel | Device |
|---|---|
| Leak sensor | Leak sensor |
| Water meter | Water meter sensor (reed pulse meter) |
| Water valve | Shut-off valve |
| Energy meter | Electricity meter sensor (optical pulse reader) |

3. Type the device's **LoRa address**: the 8 characters (0-9, A-F) on its label.
4. Choose the key: **Gateway default key**, unless the device came with its own key (**Own key**).
5. Give the device a **Name** and a **Room**. The household sees these names in alerts, so use plain words (*Kitchen sink*, *Laundry*).
6. On **Check and add**, tap **Add device**. The panel shows **Waiting for** the device, with a 3-minute countdown.
7. Wake the device: hold its button for **3 seconds**: **Boot** on the leak sensor, **USR** on the meters and the valve.
8. When the panel shows that the device **is added**, tap **Add another** or **Done**.

![max800px](img/lcd/light-19-water-devices.png)

> [Screenshots: Add device steps: TBC-18]

## 5.3 Leak protection

By default, a leak **raises an alert only**: the valve does **not** close by itself. Agree with the household whether the valve should close automatically, then set it:

1. Open **Settings › System configuration › Water › Leak protection**.
2. Turn on **Close valves automatically** if the household wants it.
3. In the table, choose which valve each leak sensor closes. The **Any new sensor** row sets the choice for sensors added later.
4. Tap **Save**.

<div class="callout-info">

Valves **never reopen by themselves**. After a leak, someone always opens the valve again on the panel or in the app. The same switch is in the panel's Quick settings as **Leak auto-close**.

</div>

## 5.4 Software update

1. Open **Settings › About › Software update**.
2. If the panel shows that an update is available, tap **Download and install**. The panel shows progress, restarts, then shows **Updated to** the new version.
3. Leave the panel powered while it updates.

**Automatic updates** (at night, 02:00 to 04:00) are **off** by default. Turn them on in the same place if the household agrees.

# 6. Fit the sensors

## 6.1 Water meter sensor

1. Find the water meter. In most homes it is near the front boundary, in a box at ground level.
2. Fit the sensor to the meter as shown [TBC-06: fitting method and photo for supported meter types].
3. Close the meter box lid.

> [Photo: water meter sensor fitted: TBC-06]

## 6.2 Electricity meter sensor

1. Find the electricity meter and the small light on it that flashes as power is used (often marked *1000 imp/kWh*).
2. Attach the sensor over that light as shown [TBC-07: attachment method and photo].
3. Close the meter box door as normal.

> [Photo: electricity meter sensor fitted: TBC-07]

<div class="callout-danger">

Do not open, remove or touch anything inside the electricity meter. The sensor only sits on the outside of the meter's cover.

</div>

## 6.3 Leak sensors

1. Choose where a leak is most likely: under the kitchen sink, behind the washing machine, near the hot water system, or beside a toilet.
2. Place the sensor **flat on the floor** [TBC-08: which side faces down], where water would collect first.
3. Make sure its room matches the name given on the panel.

> [Photo: leak sensor placed under a sink: TBC-08]

# 7. Shut-off valve

1. Switch on the valve [TBC-09: power switch or battery tab].
2. **Plumbed in:** a licensed plumber fits the valve to the water supply first (see the *Plumbing Fitment Guide*) [TBC-19: keep as a separate guide?].
3. **Demonstration only:** stand the valve upright near the panel. Do not connect it to a tap or a pipe.

<div class="callout-info">

The valve saves its battery by checking in with the panel about **every 15 minutes**. A close or open command waits for its next check-in, so the valve does not always move straight away. If the valve has not answered after **20 minutes**, the panel shows **Valve not changed**.

</div>

# 8. Check that everything works

## 8.1 Every device is showing

1. On the panel, open **Settings › System configuration**.
2. Check that each device shows with its battery: water meter sensor, electricity meter sensor, leak sensors and shut-off valve.

![max800px](img/lcd/light-16-system-config.png)

3. Open the **Water** page. Check that the valve shows **Open** and each leak sensor shows **Dry**.

![max800px](img/lcd/light-03-water.png)

<div class="callout-info">

Sensors report every minute or so; the valve about every 15 minutes. A device can take up to **15 minutes** to show after it is put in place. `--` on the panel means *no value yet*, not zero.

</div>

## 8.2 Test a leak

Do this once with the household, so they know what a leak alert looks like.

1. Put a leak sensor in a shallow dish with a few millimetres of water, or wipe a wet cloth across its contacts.
2. Within about a minute the panel wakes up and shows a red **Leak detected** card with the room name. Phones linked to the home get a **leak alert**.
3. If **Close valves automatically** is on (section 5.3), the valve card shows **Closing…**, then **Closed** when the valve confirms. This can take up to about 15 minutes.

![max800px](img/lcd/leak-toast-real.png)

4. Take the sensor out of the water and dry it. The panel shows **Leak stopped**. Tap **Acknowledge**.
5. If the valve closed, open it again: on the panel, open **Water** and tap **Open valve**. Wait until it shows **Open**.

<div class="callout-info">

The panel has **no speaker**. Alerts are shown on the screen and sent to phones; there is no alarm sound.

</div>

# 9. Troubleshooting

| Problem | What to do |
|---|---|
| The screen stays dark | Check the USB cable at both ends and that the power point is switched on. |
| The panel will not join Wi-Fi | Re-enter the password; move the panel closer to the router. |
| The panel shows **Almost ready** | The panel was not prepared for the cloud. Contact support with the **Panel ID** shown. |
| The link code shows `--` | Wait up to 90 seconds. The code appears by itself once the panel reaches the cloud. |
| **Add device** says *Ask your installer to set the LoRa frequency* | Set the frequency first (section 5.1). |
| **Waiting for** the device runs out | Check the address on the label, hold the device's button for 3 seconds again, and stay within range. |
| A device shows `--` or no data | Wait 15 minutes. Check it is in place and switched on. |
| The valve stays on **Closing…** | Normal for up to about 15 minutes. After 20 minutes the panel shows **Valve not changed**: check the valve is switched on, then try again. |

# 10. Hand over to the household

Before you leave:

1. Make sure the household has the **Floconnex User Guide**.
2. Link the panel to the household's app [TBC-20: hand-over with the app's Installer mode and *I have a handover code*]:
    - On the panel, open **Settings › Home** to show the link code.
    - The household follows *Get started with the app* in the *Floconnex User Guide*.
3. Walk the household through the leak test (section 8.2) and opening the valve.
4. Tell the household whether the valve closes automatically on a leak (section 5.3).

# 11. Getting help

[TBC-10: support name, email, phone and hours]

When you contact support, please give the **Panel ID** (Settings › Installer access or Settings › About), what you see on the screen, and a photo of the panel if you can.
