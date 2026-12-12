---
sidebar_position: 1
---

# Floconnex Installer Guide

This guide takes a Floconnex kit from the box to a working, protected home. Look at each picture and follow the steps: the red numbers on a picture match the numbers in the steps under it.

| You are | Read |
|---|---|
| **A household with a ready-paired kit** | Every step **except** the ones marked **Installer only**. |
| **A professional installer** | Every step. |

There are two Floconnex apps:

| App | Who uses it | Guide |
|---|---|---|
| **Floconnex Installer** | The installer, to set up the panel and its devices | This guide |
| **Floconnex** | The household, for alerts and the valve | *Floconnex User Guide* |

<div class="callout-info">

**Screens may differ slightly.** Floconnex software is updated over time. If a screen looks a little different, carry on, and tell us about it (see *Getting help*).

</div>

# 1. What is in the box

| Item | What it does |
|---|---|
| Wall panel (touch screen) | Shows water, energy and alerts. Talks to the sensors and the valve by radio, and to the Floconnex app over Wi-Fi. |
| USB power adaptor and cable | Powers the wall panel. |
| Water meter sensor | Counts the water the home uses. |
| Electricity meter sensor | Reads the electricity meter's flashing light. |
| Leak sensor (1 or more) | Raises the alarm when it gets wet. |
| Shut-off valve | Closes the water supply when told to. |

> [Photo of the full kit contents: TBC-01]

<div class="callout-warning">

Check everything is in the box before you start. If something is missing, contact support.

</div>

# 2. Before you start

You need:

- the home's **Wi-Fi name and password** [TBC-02: supported Wi-Fi bands];
- a **power point** near where the panel will go;
- access to the **water meter** and the **electricity meter**;
- **Installer only:** a phone with the **Floconnex Installer** app, on the **same Wi-Fi** as the panel, and the panel's installer password [TBC-24].

<div class="callout-danger">

Connecting the shut-off valve to the water pipes is **plumbing work**: only a licensed plumber may do it. Nothing else in this guide needs tools or a tradesperson.

</div>

# 3. Step 1 · Place and power the panel

1. Choose a spot: indoors, near a power point, out of direct sun, in a room the household passes often, with good Wi-Fi (at least two bars on a phone) [TBC-16: maximum distance to the sensors].
2. Mount or stand the panel [TBC-03: wall mount or desk stand].
3. Plug the USB cable into the panel and the adaptor, then into the power point, and switch it on.
4. The panel shows the Floconnex logo for a few seconds.

![max800px](img/fig/panel-splash.png)

*Figure 1: The panel starting.*

<div class="callout-warning">

The panel has no battery. Without power it cannot raise a leak alert or close the valve. Keep it plugged in at all times.

</div>

# 4. Step 2 · Set up the panel

The first time it starts, the panel walks you through **4 short screens** (about two minutes).

## 4.1 Welcome

![max800px](img/fig/panel-welcome.png)

*Figure 2: Welcome.* 1 = **Start**.

1. Tap **Start** (1).

<div class="callout-info">

If the panel shows **Almost ready** instead, it has not been prepared for the cloud. Contact support with the **Panel ID** on the screen.

</div>

## 4.2 Wi-Fi

![max800px](img/fig/panel-wifi-list.png)

*Figure 3: Choose the network.* 1 = the home's network. 2 = **Set up later**.

1. Tap the home's network (1). The strongest networks are at the top.

![max800px](img/fig/panel-wifi-password.png)

*Figure 4: Type the password.* 1 = **Password** field. 2 = **Join**.

2. Tap the **Password** field (1), type the Wi-Fi password and tap **Join** (2).

![max800px](img/fig/panel-wifi-joined.png)

*Figure 5: Connected.* 1 = **Connected**. 2 = **Continue**.

3. Wait for **Connected** (1), up to a minute, then tap **Continue** (2).

| If the panel says | Do this |
|---|---|
| *Wrong password. Try again.* | Type the password again; check upper and lower case. |
| *Network not available.* | Move the panel closer to the router, or pick another network. |
| *Connected, but the internet is not reachable.* | Check the internet on another device; restart the router. |

## 4.3 Time zone

1. The panel starts on **Sydney**. If the time is right, tap **Confirm**.
2. Otherwise tap **Change**, pick the city, then **Confirm**.

> [Picture: Time zone screen: TBC-25]

## 4.4 Link to the app

![max800px](img/fig/panel-link-code.png)

*Figure 6: Link to the app.* 1 = the 6-digit code. 2 = the same code as a QR code. 3 = time left; a new code comes every 10 minutes.

- **Household installing the kit:** leave the panel on this screen and follow *Step 4 · Set up your home* in the *Floconnex User Guide*. Then come back to Step 4 of this guide.
- **Professional installer:** tap **Set up later**. The household links the panel at hand-over (Step 7).

# 5. Step 3 · Installer only: the Floconnex Installer app

Skip this step if your kit came ready-paired.

The **Floconnex Installer** app sets the panel's radio channel and adds the sensors and the valve. It talks to the panel directly over the home's Wi-Fi.

## 5.1 Install the app

1. Install **Floconnex Installer** [TBC-04: store links]. It needs Android 9 or later.
2. Open it and allow the camera when asked (to scan QR codes). There is no account to create.

## 5.2 Log in to the panel

On the panel, open **Settings › Installer access**:

![max800px](img/fig/panel-installer-access.png)

*Figure 7: Installer access on the panel.* 1 = QR code for the app. 2 = **Panel ID**. 3 = password: *Default* or *Set by installer*. 4 = **Close**.

1. In the app, the home screen **Find your gateway** lists the panels it hears. Tap **Connect** on yours.
2. Tap **Scan the panel QR** and scan the QR code (1). While the panel still has its default password, the QR code fills in everything. Otherwise type the password [TBC-24].
3. Tap **Log in**. When the app shows **Verified**, tap **Open gateway**.
4. On the panel, tap **Close** (4).

> [Picture: Floconnex Installer app, Log in and Verified: TBC-18]

<div class="callout-info">

Panel not listed? Check the phone is on the panel's Wi-Fi, then tap **Address** and type the panel's IP address. The session ends after 15 minutes without use: tap **Log in again**.

</div>

## 5.3 Set the radio channel

<img src={require("./img/fig/installer-lora-tab.png").default} width="300" />

*Figure 8: The LoRa tab.* 1 = **Add**. 2 = **Add room**. 3 = the panel's channel. 4 = **Change channel**. 5 = devices that have joined. 6 = **LoRa** tab.

1. Open the **LoRa** tab (6).
2. Tap **Change channel** (4) (or **Set frequency** on a new panel). The app selects the lowest free channel.
3. Tap **Set CH1** (or the channel shown). The channel appears in (3).

<div class="callout-warning">

Set the channel **before** you add devices. One building can have up to 5 panels, each on its own channel (CH1 to CH5).

</div>

## 5.4 Add the devices

Repeat for each sensor and the valve. A panel takes up to **12 devices**, of which **4 valves**.

1. On the **LoRa** tab, tap **Add** (1).
2. **Which device?** Tap **Scan device label** and scan the QR code on the device, or pick it from the list the panel has heard. Tap **Next: kind and name**.
3. **What is it?** Choose the kind:

| In the app | Device |
|---|---|
| Water leak sensor | Leak sensor |
| Water meter | Water meter sensor |
| Optical power meter | Electricity meter sensor |
| Water valve | Shut-off valve |

4. Type a short **Name** the household understands (*Kitchen sink*, *Laundry*). Tap **Next: review**.
5. Tap **Add to gateway**.
6. Wake the device: hold its button for **3 seconds** (**Boot** on the leak sensor, **USR** on the meters and the valve).
7. When the app shows **Added and reporting**, tap **Done**. The count in (5) goes up.

> [Pictures: Add device steps in the Floconnex Installer app: TBC-18]

## 5.5 Rooms

1. Tap **Add room** (2) and type a room name (*Kitchen*, *Laundry*).
2. Tap a device and choose its room. The household sees the room in leak alerts.

## 5.6 Leak protection (on the panel)

By default a leak **raises an alert only**: the valve does **not** close by itself. Ask the household what they want:

1. On the panel, open **Settings › System configuration › Water › Leak protection**.
2. Turn on **Close valves automatically** if the household wants it, and choose which valve each sensor closes.
3. Tap **Save**.

> [Picture: Leak protection screen: TBC-26]

<div class="callout-info">

The valve **never reopens by itself**. After a leak someone opens it again, on the panel or in the Floconnex app.

</div>

## 5.7 Software update (on the panel)

1. On the panel, open **Settings › About › Software update**.
2. If an update is shown, tap **Download and install**. Keep the panel powered until it restarts.

# 6. Step 4 · Fit the sensors

## 6.1 Water meter sensor

1. Find the water meter (usually near the front boundary, in a box at ground level).
2. Fit the sensor to the meter as shown [TBC-06].
3. Close the meter box lid.

> [Photo: water meter sensor fitted: TBC-06]

## 6.2 Electricity meter sensor

1. Find the electricity meter and its small flashing light (often marked *1000 imp/kWh*).
2. Attach the sensor over that light as shown [TBC-07].

> [Photo: electricity meter sensor fitted: TBC-07]

<div class="callout-danger">

Do not open or touch anything inside the electricity meter. The sensor sits only on the outside of the cover.

</div>

## 6.3 Leak sensors

1. Choose where a leak is most likely: under the kitchen sink, behind the washing machine, near the hot water system, beside a toilet.
2. Place the sensor **flat on the floor** where water would collect first [TBC-08].

> [Photo: leak sensor under a sink: TBC-08]

# 7. Step 5 · Shut-off valve

1. Switch on the valve [TBC-09].
2. **Plumbed in:** a licensed plumber fits the valve to the water supply first.
3. **Demonstration only:** stand the valve near the panel. Do not connect it to a tap or pipe.

<div class="callout-info">

The valve saves its battery by checking in about **every 15 minutes**, so a close or open can take that long. After **20 minutes** without an answer the panel shows **Valve not changed**.

</div>

# 8. Step 6 · Check that everything works

## 8.1 Every device is showing

![max800px](img/fig/panel-system-config.png)

*Figure 9: Settings › System configuration.* 1 = the Water card with its device and battery. 2 = **View all water devices**. 3 = **Shown on home screen**.

1. On the panel, open **Settings › System configuration**.
2. Check each card shows its device and battery (1). Tap **View all water devices** (2) to see the leak sensors and the valve.

![max800px](img/fig/panel-water.png)

*Figure 10: The Water page.* 1 = water used today. 2 = valve state. 3 = **Close valve** / **Open valve**. 4 = leak sensors.

3. Open the **Water** page. The valve shows **Open** (2) and each leak sensor shows **Dry** (4).
4. Check every battery is **above 20 %**. A device at **20 % or less** is *low*, at **10 % or less** *critical*: fit a new battery before you hand over. The *Appendix* turns the voltage a device reports into the percent the panel shows.

<div class="callout-info">

A device can take up to **15 minutes** to show. `--` means *no value yet*, not zero.

</div>

## 8.2 Test a leak

Do this once with the household, so they know what a leak alert looks like.

1. Put a leak sensor in a shallow dish of water (a few millimetres is enough).
2. Within about a minute the panel shows the leak, with the sensor's room (1). Phones linked to the home get a leak alert.

![max800px](img/fig/panel-leak.png)

*Figure 11: A leak on the panel.* 1 = where the leak is. 2 = **OK**. 3 = **View water**.

3. Tap **View water** (3) to see which sensor is wet.
4. Dry the sensor. The panel shows **Leak stopped**: tap **Acknowledge**.
5. If the valve closed, open it again: **Water › Open valve**.

<div class="callout-info">

The panel has **no speaker**: alerts are shown on the screen and sent to phones.

</div>

# 9. Troubleshooting

| Problem | What to do |
|---|---|
| The screen stays dark | Check the USB cable at both ends and that the power point is on. |
| The panel will not join Wi-Fi | Type the password again; move the panel closer to the router. |
| The panel shows **Almost ready** | Contact support with the **Panel ID**. |
| The link code shows `--` | Wait up to 90 seconds for the panel to reach the cloud. |
| The panel says *Ask your installer to set the LoRa frequency* | Set the channel in the Floconnex Installer app (section 5.3). |
| The Installer app does not list the panel | Same Wi-Fi as the panel? Then tap **Address** and type its IP address. |
| The Installer app says *LCD refused the remote password* | Type the password again. After 5 wrong tries the panel waits a short time. |
| A device shows `--` | Wait 15 minutes. Check it is in place and switched on. |
| Home shows *battery low* or **Battery almost empty** | The device is at 20 % or less (low) or 10 % or less (critical). Fit a new battery. |
| The valve stays on **Closing…** | Normal for up to 15 minutes. After 20 minutes: check the valve is on, then try again. |

# 10. Step 7 · Hand over to the household

Check each item before you leave:

1. The household has the **Floconnex User Guide** and the **Floconnex** app [TBC-20: hand-over code].
2. The panel is linked to their home (panel **Settings › Home** shows the link code).
3. They have seen the leak test (section 8.2) and opened the valve.
4. They know whether the valve closes by itself on a leak (section 5.6), and what a *battery low* message means (*Floconnex User Guide*, section 11).
5. You logged out of the panel in the Floconnex Installer app (door icon).

# 11. Getting help

[TBC-10: support name, email, phone and hours]

Please give the **Panel ID** (panel **Settings › Installer access**), what you see on the screen, and a photo of the panel if you can.

# Appendix: Battery levels

Each sensor and the valve reports its battery **voltage**. The panel turns it into the **percent** you see on the screen and in the app. Each kind of device has its own battery, so the same voltage can mean a different percent.

| Voltage reported | Water meter and electricity meter sensors | Shut-off valve | Leak sensor |
|---|---|---|---|
| 4.2 V | 100 % | 100 % | 100 % |
| 4.1 V | 100 % | 90 % | 100 % |
| 4.0 V | 100 % | 80 % | 100 % |
| 3.9 V | 100 % | 73 % | 100 % |
| 3.8 V | 100 % | 67 % | 100 % |
| 3.7 V | 100 % | 60 % | 100 % |
| 3.6 V | 92 % | 40 % | 100 % |
| 3.5 V | 85 % | 27 % | 100 % |
| 3.4 V | 77 % | **17 % (low)** | 100 % |
| 3.3 V | 69 % | **10 % (critical)** | 100 % |
| 3.2 V | 62 % | 7 % | 100 % |
| 3.1 V | 54 % | 3 % | 95 % |
| 3.0 V | 46 % | 0 % | 82.5 % |
| 2.9 V | 38 % | 0 % | 70 % |
| 2.8 V | 31 % | 0 % | 40 % |
| 2.7 V | 23 % | 0 % | **20 % (low)** |
| 2.6 V | **15 % (low)** | 0 % | **10 % (critical)** |
| 2.5 V | **8 % (critical)** | 0 % | 5 % |
| 2.4 V | 0 % | 0 % | 3 % |
| 2.3 V | 0 % | 0 % | 2 % |
| 2.2 V | 0 % | 0 % | 0 % |

The same two limits apply to every device: **low** at **20 %** or less, **critical** at **10 %** or less. The marked rows are the first voltage, going down in 0.1 V steps, where each limit is reached.
