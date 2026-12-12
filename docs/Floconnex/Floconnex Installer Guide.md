---
sidebar_position: 1
---

# Floconnex Installer Guide

This guide takes a Floconnex kit from the box to a working, protected home. Look at each picture and follow the steps: the red numbers on a picture match the numbers in the steps under it. Each path to a screen is written as a flow, for example **Home › Settings › Installer access**, and each arrow in it is shown with a picture.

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
- **Installer only:** a phone with the **Floconnex Installer** app, connected to the **same Wi-Fi network** as the panel (the app finds the panel only on the same network), and the panel's installer password [TBC-24].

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

The first time it starts, the panel walks you through **Welcome › Wi-Fi › Time zone › Link to the app**. If nobody links the app yet, a panel delivered by Nube iO then shows **Scan with the Installer app** and **Finish setting up this panel** until the installer has done Steps 3 and 4.

## 4.1 Welcome

![max800px](img/fig/panel-welcome.png)

*Figure 2: Welcome.* 1 = **Start**.

1. Tap **Start** (1). The Wi-Fi screen opens.

<div class="callout-info">

If the panel shows **Almost ready** instead, it has not been prepared for the cloud. Contact support with the **Panel ID** on the screen.

</div>

## 4.2 Wi-Fi

![max800px](img/fig/panel-wifi-list.png)

*Figure 3: Choose the network.* 1 = the home's network. 2 = **Set up later**.

1. Tap the home's network (1). The strongest networks are at the top.

![max800px](img/fig/panel-wifi-password.png)

*Figure 4: Type the password.* 1 = **Password** field. 2 = **Join**.

2. Tap the **Password** field (1). A keyboard opens. Type the Wi-Fi password and tap **Join** (2).

![max800px](img/fig/panel-wifi-joined.png)

*Figure 5: Connected.* 1 = **Connected**. 2 = **Continue**.

3. Wait for **Connected** (1), up to a minute, then tap **Continue** (2). The Time zone screen opens.

| If the panel says | Do this |
|---|---|
| *Wrong password. Try again.* | Type the password again; check upper and lower case. |
| *Network not available.* | Move the panel closer to the router, or pick another network. |
| *Connected, but the internet is not reachable.* | Check the internet on another device; restart the router. |

## 4.3 Time zone

![max800px](img/fig/panel-setup-zone.png)

*Figure 6: Time zone.* 1 = **Confirm**. 2 = **Change**.

1. If the time zone shown is right, tap **Confirm** (1).
2. Otherwise tap **Change** (2), pick the city from the list, then **Confirm**. **Link to the app** opens (section 4.4).

## 4.4 Link to the app

![max800px](img/fig/panel-link-code.png)

*Figure 7: Link to the app.* 1 = the 6-digit code. 2 = the same code as a QR code. 3 = time left; a new code comes every 10 minutes.

- **Household installing a ready-paired kit:** leave the panel on this screen and follow *Step 4 · Set up your home* in the *Floconnex User Guide*. The setup ends when the panel says **Linked**; then go to Step 6 of this guide.
- **Professional installer**, or the household is not there yet: tap **Set up later** (bottom right). The household links the panel at hand-over (Step 9).

## 4.5 Installer only: Scan with the Installer app

After **Set up later** on Link to the app, while the installer part is still missing, the panel shows this screen once:

![max800px](img/fig/panel-installer-qr-setup.png)

*Figure 8: Scan with the Installer app (first setup).* 1 = QR code for the Floconnex Installer app. 2 = the installer password (*Default* while it was never changed; hidden here). 3 = **Skip for now**.

1. Scan the QR code (1) with the Floconnex Installer app now (section 6.3), or tap **Skip for now** (3). **Finish setting up this panel** opens next (section 4.6). Later, the same screen opens from **Settings › Installer access** (section 6.2), with **Close** instead of Skip.

## 4.6 Finish setting up this panel

![max800px](img/fig/panel-setup-ready.png)

*Figure 9: Finish setting up this panel.* 1 = *An installer needs to finish setup*. 2 = **Show what the installer needs**. 3 = **Continue to Home**. 4 = **Panel ID**. 5 = **Radio frequency**. 6 = **Add devices**. 7 = **Link your phone**.

1. Tap **Show what the installer needs** (2) to see the missing steps and the Panel ID. **OK** closes the list.
2. The checklist on the right shows what is still **Needed**: the radio frequency (5) and the devices (6) are the installer's Steps 3 and 4; the household links their phone (7) at hand-over (Step 9).
3. To use the panel meanwhile, tap **Continue to Home** (3). Home then shows:

![max800px](img/fig/panel-home-setup-not-finished.png)

*Figure 10: Home while setup is not finished.* 1 = *Setup not finished · An installer needs to finish setup · Tap to see*.

4. Tap that bar (1) to come back to **Finish setting up this panel**. After a restart the panel starts on this screen until the installer has finished.

# 5. Getting around the panel

Every setting is reached from **Home** through **Settings**. This map shows the paths used in this guide:

```
Home
 +-- bar at the bottom: Setup not finished          Figure 10, (1)
 +-- Settings (gear, top right)                     Figure 11
      +-- Account card: Link this panel               (not linked yet)
      +-- Home card: About this panel                 Figure 12, (8)
      |    +-- Check for updates > Download and install
      +-- System configuration                        Figure 12, (2)
      |    +-- Water (>)                              Figure 27, (1)
      |    |    +-- All water devices  > Add device   Figure 28, (1)
      |    |    +-- Leak protection                   Figure 28, (2)
      |    +-- Electrical (>)                         Figure 27, (2)
      +-- Home, Notifications, Rates, Display         Figure 12
      +-- (swipe up)
           +-- Time & location, Wi-Fi                 Figure 13
           +-- Installer access                       Figure 13, (3)
           +-- Factory reset
```

## 5.1 Open Settings

![max800px](img/fig/panel-home-to-settings.png)

*Figure 11: Home.* 1 = **Settings** (the gear).

1. On **Home**, tap **Settings** (1).
2. Not on Home? Tap the **back arrow** (top left) until Home shows.

## 5.2 Settings, the first screen

![max800px](img/fig/panel-settings-top.png)

*Figure 12: Settings.* 1 = **Account**. 2 = **System configuration**. 3 = **Notifications**. 4 = **Home**. 5 = **Rates**. 6 = **Display**. 7 = swipe up here to see more. 8 = **About this panel** (version and software updates).

## 5.3 Settings, further down

1. Put your finger on the right-hand column (Figure 12, 7) and **swipe up**.

![max800px](img/fig/panel-settings-bottom.png)

*Figure 13: Settings, scrolled down.* 1 = **Time & location**. 2 = **Wi-Fi**. 3 = **Installer access**.

2. **Installer access** (3) is the last row, just above **Factory reset**.
3. To go back up, swipe down. To leave Settings, tap the **back arrow** (top left).

# 6. Step 3 · Installer only: the Floconnex Installer app

Skip this step if your kit came ready-paired.

The **Floconnex Installer** app sets the panel's radio channel and adds the sensors and the valve. It talks to the panel directly over the home's Wi-Fi.

## 6.1 Install the app

1. Install **Floconnex Installer** [TBC-04: store links]. It needs Android 9 or later.
2. Open it and allow the camera when asked (to scan QR codes). There is no account to create.

## 6.2 Open Installer access on the panel

**Flow:** Home › Settings › (swipe up) › Installer access.

1. On **Home**, tap **Settings** (Figure 11, 1).
2. In Settings, swipe up on the right-hand column (Figure 12, 7).
3. Tap **Installer access** (Figure 13, 3). This screen opens:

![max800px](img/fig/panel-installer-qr.png)

*Figure 14: Installer access.* 1 = QR code for the app. 2 = **Panel ID**. 3 = password: *Set by installer* (or *Default* while it was never changed). 4 = **Close**.

4. Leave the panel on this screen and go to section 6.3.
5. When you are done, tap **Close** (4). Settings opens again at the same place.

<div class="callout-info">

During the first setup this screen opens by itself, with **Skip for now** instead of **Close** (Figure 8).

</div>

## 6.3 Log in from the app

**Flow:** Floconnex Installer › Find your gateway › Connect › Log in › Open gateway.

<img src={require("./img/fig/inst-find-gateway.png").default} width="300" />

*Figure 15: Find your gateway.* 1 = a panel: its name and **Panel ID**. 2 = **Connect**. 3 = **Address**. 4 = **Scan label QR**.

1. Open the Floconnex Installer app. **Find your gateway** lists the panels on this network. Find yours by its **Panel ID** (1; the same as Figure 14, 2) and tap **Connect** (2).

<img src={require("./img/fig/inst-login.png").default} width="300" />

*Figure 16: Log in.* 1 = **Username** (`installer`). 2 = **Password**. 3 = **Scan the panel QR**. 4 = **Log in**.

2. Tap **Scan the panel QR** (3) and scan the QR code on the panel (Figure 14, 1). While the panel still has its default password, the QR code fills in everything. Otherwise type the password (2) [TBC-24].
3. Tap **Log in** (4).

<img src={require("./img/fig/inst-verified.png").default} width="300" />

*Figure 17: Verified.* 1 = **Verified**: the app reached the panel and logged in. 2 = **Open gateway**.

4. When the app shows **Verified** (1), tap **Open gateway** (2). The panel's page opens on **Overview**.

<div class="callout-warning">

**Phone and panel must be on the same Wi-Fi network.** The app finds panels on the local network (mDNS): it only lists a panel that is on the **same network** as the phone. On a guest network, a second router or mobile data, the panel does not appear.

Panel not listed?

- First, connect the phone to the **same Wi-Fi** as the panel (the panel's network is in **Settings › Wi-Fi**, Figure 13, 2).
- Then tap **Scan label QR** (Figure 15, 4) and scan the panel's **Installer access** QR code again (Figure 14, 1).
- Still not listed: tap **Address** (Figure 15, 3) and type the panel's IP address.

</div>

<div class="callout-info">

**Coming soon:** a software update will let the panel open its **own Wi-Fi access point** for the installer. The Floconnex Installer app will then connect to the panel directly, without depending on the home's network. This guide will be updated when it is available.

The session ends after 15 minutes without use: tap **Log in again**.

</div>

## 6.4 Set the radio channel

<img src={require("./img/fig/inst-lora-tab.png").default} width="300" />

*Figure 18: The LoRa tab.* 1 = **Add**. 2 = **Add room**. 3 = the panel's channel (*Frequency not set* on a new panel). 4 = **Set frequency** / **Change channel**. 5 = devices that have joined. 6 = **LoRa** tab.

1. Tap the **LoRa** tab (6) at the bottom.
2. Tap **Set frequency** (4) (on a panel that has a channel: **Change channel**).

<img src={require("./img/fig/inst-channel.png").default} width="300" />

*Figure 19: LoRa channel.* 1 = the channel the app suggests (*lowest free*). 2 = channels already used by other panels nearby. 3 = **Set CH…**.

3. The app selects the lowest free channel (1); channels used by other panels in the building are marked (2). Tap **Set CH…** (3). The channel now shows in Figure 18 (3).

<div class="callout-warning">

Set the channel **before** you add devices. One building can have up to 5 panels, each on its own channel (CH1 to CH5). On a panel that already has devices the app asks **Force …?**: every device must then be woken again (hold its button 3 seconds) to find the new channel.

</div>

## 6.5 Add the devices in the app

Repeat for each sensor and the valve. A panel takes up to **12 devices**, of which **4 valves**. (You can also add them on the panel: Step 4.)

**Flow:** LoRa › Add › Device › Kind & name › Review & add.

1. On the **LoRa** tab, tap **Add** (Figure 18, 1).

<img src={require("./img/fig/inst-add-which.png").default} width="300" />

*Figure 20: Which device?* 1 = a device the panel has heard. 2 = **Add device**: type or scan the address instead.

2. Wake the device (hold its button 3 seconds) so the panel hears it, then tap it in the list (1). Not in the list? Tap **Add device** (2).

<img src={require("./img/fig/inst-add-address.png").default} width="300" />

*Figure 21: The device's address and key.* 1 = **Device address** (8 characters, on the label). 2 = **Scan device label**. 3 = **Device key** (already filled in). 4 = **Next: kind and name**.

3. Check the **Device address** (1), or tap **Scan device label** (2) and scan the QR code on the device. Leave the **Device key** (3) as it is unless the label shows its own key. Tap **Next: kind and name** (4).

<img src={require("./img/fig/inst-add-kind.png").default} width="300" />

*Figure 22: What is it?* 1 = **Water leak sensor**. 2 = **Water meter**. 3 = **Optical power meter** (electricity meter sensor). 4 = **Water valve**. 5 = **Next: review**.

4. Tap the kind (1 to 4). Below the kinds, type a short **Device name** the household understands (*Laundry*, *Kitchen sink*). Tap **Next: review** (5).

<img src={require("./img/fig/inst-add-review.png").default} width="300" />

*Figure 23: Review and add.* 1 = address, kind and name. 2 = **Add to gateway**.

5. Check the details (1) and tap **Add to gateway** (2).

<img src={require("./img/fig/inst-add-waiting.png").default} width="300" />

*Figure 24: Waiting for the device.* 1 = which button to hold (**Boot** on a leak sensor). 2 = the app waits for the device's first message. 3 = **Continue in the background**.

6. Hold the device's button for **3 seconds** (1): **Boot** on the leak sensor, **USR** on the meters and the valve. A short press is not enough.
7. The app waits (2). You can tap **Continue in the background** (3) and add the next device meanwhile.

<img src={require("./img/fig/inst-add-done.png").default} width="300" />

*Figure 25: Added.* 1 = *Added to* the panel. 2 = the device's first readings, with its battery. 3 = **Done**.

8. When the app shows **Added to** the panel (1), tap **Done** (3). The battery (2) should be above the *low* level (see the *Appendix*).

## 6.6 Rooms and the panel's name

1. On the **LoRa** tab, tap **Add room** (Figure 18, 2) and type a room name (*Kitchen*, *Laundry*).
2. Tap a device in the list and choose its room. The household sees the room in leak alerts.

## 6.7 Manage the panel

**Flow:** the panel's page › wrench (top right) › Manage.

<img src={require("./img/fig/inst-manage.png").default} width="300" />

*Figure 26: Manage.* 1 = **Save to file** (LoRa backup). 2 = **Open file**. 3 = **Rename** the panel. 4 = **Factory reset…**.

- **Save to file** (1) keeps the address, kind and name of every device. On a replacement panel, **Open file** (2), then wake each device again.
- **Rename** (3) gives the panel a name that is easy to find in the app.
- **Factory reset…** (4) wipes the panel's devices and settings. Use it only when you must start again; back up first.

When you are done, log out of the panel (door icon, top right) and tap **Close** on the panel's Installer access screen.

# 7. Step 4 · Installer only: add devices on the panel

The same devices can be added on the panel itself, without the app. The radio channel must be set first (section 6.4).

**Flow:** Home › Settings › System configuration › Water › All water devices › Add device.

1. On **Home**, tap **Settings** (Figure 11, 1), then **System configuration** (Figure 12, 2).

![max800px](img/fig/panel-systemconfig.png)

*Figure 27: System configuration.* 1 = open **Water** (leak sensors, water meter, valve). 2 = open **Electrical** (electricity meter).

2. Tap the arrow on **Water** (1). For the electricity meter, tap the arrow on **Electrical** (2) instead.

![max800px](img/fig/panel-water-details.png)

*Figure 28: Water.* 1 = **All water devices**. 2 = **Leak protection** (Step 5).

3. Tap **All water devices** (1).

![max800px](img/fig/panel-water-devices.png)

*Figure 29: Water devices.* 1 = a device, with its battery and signal. 2 = **Panel capacity** (12 devices). 3 = **Add device**.

4. Tap **Add device** (3). The add steps open (Step 1 of 5 to Step 5 of 5).

![max800px](img/fig/panel-add-kind.png)

*Figure 30: What are you adding?* 1 = **Leak sensor**. 2 = **Water meter**. 3 = **Water valve**. 4 = **Next**.

5. Tap the kind (1, 2 or 3), then **Next** (4).

![max800px](img/fig/panel-add-address.png)

*Figure 31: LoRa address.* 1 = **LoRa address** field. 2 = **Next**.

6. Tap the field (1) and type the **8 characters** printed on the device label under the QR code. Tap **Next** (2).

![max800px](img/fig/panel-add-key.png)

*Figure 32: The key.* 1 = **Gateway default key**. 2 = **Own key**. 3 = **Next**.

7. Leave **Gateway default key** (1) selected, unless the label shows its own key (2). Tap **Next** (3).

![max800px](img/fig/panel-add-name.png)

*Figure 33: Name and room.* 1 = **Name**. 2 = **Room**. 3 = **Next**.

8. Type a **Name** (1) the household understands, pick the **Room** (2) and tap **Next** (3).

![max800px](img/fig/panel-add-review.png)

*Figure 34: Check and add.* 1 = the details to check. 2 = **Add device**.

9. Check the details (1) and tap **Add device** (2).
10. The panel shows **Waiting for** the device, with a 3-minute countdown. Hold the device's button for **3 seconds** (**Boot** on the leak sensor, **USR** on the meters and the valve).
11. When the panel says the device **is added**, tap **Add another** or **Done**.

# 8. Step 5 · Installer only: leak protection and updates

## 8.1 Leak protection

By default a leak **raises an alert only**: the valve does **not** close by itself. Ask the household what they want.

**Flow:** Home › Settings › System configuration › Water › Leak protection.

1. Open **Settings › System configuration** (Figures 10 and 11) and tap the arrow on **Water** (Figure 27, 1).
2. Tap **Leak protection** (Figure 28, 2).

![max800px](img/fig/panel-leak-protection.png)

*Figure 35: Leak protection.* 1 = **Close valves automatically**. 2 = which valve each sensor closes. 3 = **Save**.

3. Turn on **Close valves automatically** (1) if the household wants it.
4. For each sensor, tick the valve it closes (2). The **Any new sensor** row is used for sensors added later.
5. Tap **Save** (3).

<div class="callout-info">

The valve **never reopens by itself**. After a leak someone opens it again, on the panel or in the Floconnex app. A valve must be added first: without one, a leak only alerts.

</div>

## 8.2 Software update

**Flow:** Home › Settings › About this panel › Check for updates › Download and install.

1. On **Home**, tap **Settings** (Figure 11, 1), then **About this panel** in the Home card (Figure 12, 8). The top card shows the **Version**.
2. Tap **Check for updates**. If a new version exists, the card shows **Update … is available**.
3. Tap **Download and install**. The panel shows *Updating software. Do not unplug.* with a countdown, then **the screen turns off**.
4. Wait: the screen stays dark for about **3 to 10 minutes** while the update installs. Touches do nothing meanwhile. **Do not unplug the panel.**
5. The panel restarts by itself on the new version. After about a minute **About this panel** shows the new version, **State: Confirmed**.

<div class="callout-info">

**Automatic updates** (in the same card) install at night, 02:00 to 04:00, when the panel is idle. The household sees the same update in the Floconnex app (**Devices**). **Roll back** in the same card returns to the earlier version: use it only if support asks.

</div>

# 9. Step 6 · Fit the sensors

## 9.1 Water meter sensor

1. Find the water meter (usually near the front boundary, in a box at ground level).
2. Fit the sensor to the meter as shown [TBC-06].
3. Close the meter box lid.

> [Photo: water meter sensor fitted: TBC-06]

## 9.2 Electricity meter sensor

1. Find the electricity meter and its small flashing light (often marked *1000 imp/kWh*).
2. Attach the sensor over that light as shown [TBC-07].

> [Photo: electricity meter sensor fitted: TBC-07]

<div class="callout-danger">

Do not open or touch anything inside the electricity meter. The sensor sits only on the outside of the cover.

</div>

## 9.3 Leak sensors

1. Choose where a leak is most likely: under the kitchen sink, behind the washing machine, near the hot water system, beside a toilet.
2. Place the sensor **flat on the floor** where water would collect first [TBC-08].

> [Photo: leak sensor under a sink: TBC-08]

# 10. Step 7 · Shut-off valve

1. Switch on the valve [TBC-09].
2. **Plumbed in:** a licensed plumber fits the valve to the water supply first.
3. **Demonstration only:** stand the valve near the panel. Do not connect it to a tap or pipe.

<div class="callout-info">

The valve saves its battery by checking in about **every 15 minutes**, so a close or open can take that long. After **20 minutes** without an answer the panel shows **Valve not changed**.

</div>

# 11. Step 8 · Check that everything works

## 11.1 Every device is showing

**Flow:** Home › Settings › System configuration › Water › All water devices.

1. Open **Water devices** as in Step 4 (Figures 15 to 17).
2. Check each device shows a **battery** and a **signal** (Figure 29, 1). Do the same for **Electrical** (Figure 27, 2).
3. Check every battery is **above 20 %**. A device at **20 % or less** is *low*, at **10 % or less** *critical*: fit a new battery before you hand over. The *Appendix* turns the voltage a device reports into the percent the panel shows.
4. Go back to **Home** and open the **Water** tile.

![max800px](img/fig/panel-water.png)

*Figure 36: The Water page.* 1 = water used today. 2 = valve state. 3 = **Close valve** / **Open valve**. 4 = leak sensors.

5. The valve shows **Open** (2) and each leak sensor shows **Dry** (4).

<div class="callout-info">

A device can take up to **15 minutes** to show. `--` means *no value yet*, not zero.

</div>

## 11.2 Test a leak

Do this once with the household, so they know what a leak alert looks like.

1. Put a leak sensor in a shallow dish of water (a few millimetres is enough).
2. Within about a minute the panel shows the leak with the sensor's room. Phones linked to the home get a leak alert.

![max800px](img/fig/panel-leak.png)

*Figure 37: A leak on the panel.* 1 = where the leak is. 2 = **OK**. 3 = **View water**.

3. Tap **View water** (3) to see which sensor is wet.
4. Dry the sensor. The panel shows **Leak stopped**: tap **Acknowledge**.
5. If the valve closed, open it again: **Water › Open valve** (Figure 36, 3).

<div class="callout-info">

The panel has **no speaker**: alerts are shown on the screen and sent to phones.

</div>

# 12. Troubleshooting

| Problem | What to do |
|---|---|
| The screen stays dark | Check the USB cable at both ends and that the power point is on. |
| The panel will not join Wi-Fi | Type the password again; move the panel closer to the router. |
| The panel shows **Almost ready** | Contact support with the **Panel ID**. |
| The link code shows `--` | Wait up to 90 seconds for the panel to reach the cloud. |
| **Add device** says *Ask your installer to set the LoRa frequency* | Set the channel in the Floconnex Installer app (section 6.4). |
| The Installer app does not list the panel | The phone must be on the **same Wi-Fi network** as the panel. Connect it, then tap **Scan label QR** and scan the panel's Installer access QR code again (section 6.3). |
| The Installer app says *LCD refused the remote password* | Type the password again. After 5 wrong tries the panel waits a short time. |
| A device shows `--` | Wait 15 minutes. Check it is in place and switched on. |
| Home shows *battery low* or **Battery almost empty** | The device is at 20 % or less (low) or 10 % or less (critical). Fit a new battery. |
| After linking, **Settings** still shows *Not linked* | Restart the panel (switch it off and on at the power point). Software 0.10.12 and later updates the card at once (section 8.2). |
| The valve stays on **Closing…** | Normal for up to 15 minutes. After 20 minutes: check the valve is on, then try again. |

# 13. Step 9 · Hand over to the household

Check each item before you leave:

1. The household has the **Floconnex User Guide** and the **Floconnex** app [TBC-20: hand-over code].
2. Link the panel to the household's home. On Home, tap the bar *Not linked yet · Link to the app*, or open **Settings › Link this panel** (or **Settings › Home › Link to the app**). The code screen opens (Figure 7).


   The household types this code in the Floconnex app (*Step 4 · Set up your home* in the *Floconnex User Guide*). The panel shows **Linked**.
3. They have seen the leak test (section 11.2) and opened the valve.
4. They know whether the valve closes by itself on a leak (section 8.1), and what a *battery low* message means (*Floconnex User Guide*, section 11).
5. You logged out of the panel in the Floconnex Installer app (door icon).

# 14. Getting help

[TBC-10: support name, email, phone and hours]

Please give the **Panel ID** (**Home › Settings › Installer access**, Figure 14, 2), what you see on the screen, and a photo of the panel if you can.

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
