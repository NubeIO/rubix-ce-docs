---
sidebar_position: 2
---

# Floconnex User Guide

Floconnex watches your home's water and energy, and tells you quickly when water escapes. This guide is for the household. Look at each picture and follow the steps: the red numbers on a picture match the numbers in the steps under it.

| App | Who uses it | Guide |
|---|---|---|
| **Floconnex** | You, the household: alerts, the valve, everyday use | This guide |
| **Floconnex Installer** | Your installer only | *Floconnex Installer Guide* |

You only need the **Floconnex** app. Inside the app its name reads *Floconnex Home*.

If your kit is not installed yet, start with the *Floconnex Installer Guide*.

<div class="callout-info">

**Screens may differ slightly.** Floconnex software is updated over time. If a screen looks a little different, carry on, and tell us about it (see *Getting help*).

</div>

# 1. Your kit at a glance

| Part | Where | What it does |
|---|---|---|
| **Wall panel** | Inside, near a power point | The heart of the kit: hears every sensor, spots a leak, shows the alert and controls the valve. |
| **Leak sensors** | On the floor where a leak is likely | Tell the panel when they get wet. |
| **Water meter sensor** | On your water meter | Measures the water you use. |
| **Electricity meter sensor** | On your electricity meter | Measures the energy you use. |
| **Shut-off valve** | On your water supply | Closes the water when you, or the panel, tell it to. |
| **Floconnex app** | Your phone | Alerts you anywhere and lets you close or open the valve. |

<div class="callout-warning">

Leaks are detected **on the wall panel**. Keep it plugged in and switched on at all times.

</div>

# 2. Step 1 · Install the app

1. Install the **Floconnex** app on your phone [TBC-04: Google Play and App Store links, QR codes].
2. Do **not** install *Floconnex Installer*: that app is for installers.

# 3. Step 2 · Create your account

<img src={require("./img/fig/app-welcome.png").default} width="300" />

*Figure 1: Welcome.* 1 = **Get started**. 2 = **I already have an account**.

1. Open the app and tap **Get started** (1). Already have an account? Tap (2) and sign in.

<img src={require("./img/fig/app-create-account.png").default} width="300" />

*Figure 2: Create account.* 1 = **Your name**. 2 = **Username**. 3 = **Email**. 4 = **Password**. 5 = **Confirm password**. 6 = **Create account**.

2. Fill in (1) to (5) and tap **Create account** (6).
3. We email you a **6-digit code**. Type it in the app.

# 4. Step 3 · Allow leak alerts

<img src={require("./img/fig/app-allow-alerts.png").default} width="300" />

*Figure 3: Leak alerts.* 1 = **Leak and valve alerts**. 2 = **Allow notifications**. 3 = **Not now**.

1. Keep **Leak and valve alerts** on (1).
2. Tap **Allow notifications** (2).

<div class="callout-warning">

If you tap **Not now** (3), you will not get leak alerts on your phone. You can turn them on later in your phone's settings for the Floconnex app.

</div>

# 5. Step 4 · Set up your home

## 5.1 The code on the panel

You need the **6-digit code** on the wall panel. The panel shows it at the end of its first setup:

![max800px](img/fig/panel-link-code.png)

*Figure 4: The code on the panel.* 1 = the 6-digit code. 2 = the same code as a QR code. 3 = time left; a new code comes every 10 minutes.

**Panel no longer showing the code?** On Home, tap the bar *Not linked yet · Link to the app*, or follow **Home › Settings › Link this panel** (also at **Settings › Home › Link to the app**):

1. On the panel's **Home**, tap **Settings** (Figure 8, 7).

![max800px](img/fig/panel-settings-unlinked.png)

*Figure 5: Settings on a panel that is not linked yet.* 1 = *No account linked*. 2 = **Link this panel**.

2. Tap **Link this panel** (2). The code screen (Figure 4) opens.

## 5.2 Link your home in the app

1. In the app, tap **Set up a new home**. (Your installer gave you a hand-over code? Tap **I have a handover code** instead [TBC-20].)
2. **Your home:** type a **Home name** (for example *Smith house*) and tap **Continue**. Your address comes from the wall panel.

<img src={require("./img/fig/app-link-panel.png").default} width="300" />

*Figure 6: Link your wall panel.* 1 = the 6 code boxes. 2 = **Link panel**. 3 = **Link later**.

3. Type the code from the panel (Figure 4, 1) into the boxes (1), or tap **Scan QR code** and point the camera at the QR code (Figure 4, 2).
4. Tap **Link panel** (2).

![max800px](img/fig/panel-linked.png)

*Figure 7: The panel is linked.* 1 = your home's name. 2 = **Open dashboard**.

5. The panel shows **Linked to** your home (1), then opens its Home screen by itself. (On panel software 0.10.11, **Settings** may still say *Not linked* until the panel restarts.)
6. **Name your panel** (for example *Kitchen*), then **Continue**.
7. **Invite your household** now, or tap **Skip for now** (see section 9.2).

| If the app says | Do this |
|---|---|
| The code is not right | Read the code on the panel again. A panel that has just connected can take a minute. |
| The code ran out | Type the new code shown on the panel. |
| The panel is not connected | Check the panel's power and Wi-Fi, then try again. |

# 6. The wall panel

## 6.1 Home screen

![max800px](img/fig/panel-home.png)

*Figure 8: Home.* 1 = **Weather**. 2 = **Water**. 3 = **Electrical**. 4 = **Analysis**. 5 = **Insights**. 6 = home status. 7 = **Settings**.

- Tap a tile (1 to 4) to open its page. Tap the **back arrow** to return.
- **Insights** (5) lists recent changes in your home.
- The bar at the bottom (6) reads *Your home is protected* when everything is normal.
- **Settings** (7) is on every page, top right.
- Pull down from the top edge for **Quick settings**: Wi-Fi, theme, text size, brightness.

## 6.2 Getting around the panel

Everything is reached from **Home**. This map shows where things are:

```
Home
 +-- tiles: Weather, Water, Electrical, Analysis     Figure 8, (1) to (4)
 +-- Settings (gear, top right)                      Figure 8, (7)
      +-- Account (your name, this panel, help)      Figure 9, (1)
      +-- System configuration (your devices)        Figure 9, (2)
      +-- Notifications, Home, Rates, Display        Figure 9, (3) to (6)
      +-- (swipe up)
           +-- Time & location, Wi-Fi                Figure 10, (1) and (2)
           +-- Installer access (for your installer)
           +-- Factory reset (only if support asks)
```

1. Tap **Settings** on Home (Figure 8, 7).

![max800px](img/fig/panel-settings-top.png)

*Figure 9: Settings.* 1 = **Account**. 2 = **System configuration**. 3 = **Notifications**. 4 = **Home**. 5 = **Rates**. 6 = **Display**. 7 = swipe up here to see more. 8 = **About this panel** (version and software updates).

2. To see more, put your finger on the right-hand column (7) and **swipe up**.

![max800px](img/fig/panel-settings-bottom.png)

*Figure 10: Settings, scrolled down.* 1 = **Time & location**. 2 = **Wi-Fi**. 3 = **Installer access** (for your installer).

3. To go back, tap the **back arrow** (top left) until Home shows.

## 6.3 When the panel is idle

![max800px](img/fig/panel-standby.png)

*Figure 11: Idle screen.* 1 = **Touch to wake**.

After a while without a touch, the panel dims and shows a clock. Touch the screen to wake it (1).

## 6.4 Water page

![max800px](img/fig/panel-water.png)

*Figure 12: Water.* 1 = water used today. 2 = valve: **Open** or **Closed**. 3 = **Close valve** / **Open valve**. 4 = leak sensors: **Dry** or **Leak**.

The **Electrical** page shows the power you use now and today's cost. **Analysis** gives a home health score and your use by day, week, month or year.

# 7. When a leak is detected

When a leak sensor gets wet, within about a minute:

- the **panel** wakes up and shows where the leak is (Figure 13);
- **every phone** in your household gets a leak alert (Figure 14);
- the **valve** does **not** close by itself, unless your installer turned on automatic closing. Close it yourself (section 8).

![max800px](img/fig/panel-leak.png)

*Figure 13: A leak on the panel.* 1 = where the leak is. 2 = **OK**. 3 = **View water**.

<img src={require("./img/fig/app-leak.png").default} width="300" />

*Figure 14: A leak in the app.* 1 = **Hold to close water valve** (hold for 1 second). 2 = call the emergency line [TBC-27]. 3 = **It's a false alarm**.

## What to do

1. **Close the valve:** in the app, hold (1) for 1 second, or on the panel tap **View water** (Figure 13, 3), then **Close valve**.
2. **Go and check** the room shown. Look for water on the floor, a dripping pipe, the washing machine hose or the hot water system.
3. **Real leak:** keep the water off, call a plumber, move valuables away from the water, and take photos for your insurer.
4. **False alarm** (a mop, a spilled glass): dry the sensor and put it back; in the app tap **It's a false alarm** (3).
5. When the sensor is dry, the panel shows **Leak stopped**: tap **Acknowledge**.
6. Open the valve again (section 8). It **never reopens by itself**.

<div class="callout-danger">

If water is near power points, appliances or the switchboard, keep away and call an electrician or emergency services. Your safety comes first.

</div>

<div class="callout-info">

The wall panel has **no speaker**: there is no alarm sound. Keep leak alerts allowed on your phone.

</div>

# 8. Close or open the valve

## 8.1 On the wall panel

1. Open the **Water** page and tap **Close valve** (Figure 12, 3).

![max800px](img/fig/panel-valve-confirm.png)

*Figure 15: Confirm.* 1 = the valve's state now. 2 = **Close valve**. 3 = **Cancel**.

2. Tap **Close valve** (2).

![max800px](img/fig/panel-valve-closed.png)

*Figure 16: Done.* 1 = **Closed**. 2 = *Valve closed, confirmed by the valve*. 3 = **Done**.

3. When the valve confirms, the panel shows **Closed** (1). Tap **Done** (3).

To open the valve again, tap **Open valve** on the same page.

## 8.2 In the app

<img src={require("./img/fig/app-home.png").default} width="300" />

*Figure 17: App Home.* 1 = home status. 2 = **Close** / **Open** for the main water valve. 3 = **Water** tile. 4 = the tabs: Home, Water, Energy, Activity, Settings.

1. On **Home**, tap **Close** next to **Main water valve** (2).

<img src={require("./img/fig/app-close-valve.png").default} width="300" />

*Figure 18: Confirm in the app.* 1 = **Close valve**. 2 = **Cancel**.

2. Tap **Close valve** (1).
3. To open it again, tap **Open**. There is no second question.

| Who | Close | Open |
|---|---|---|
| Anyone at the wall panel | yes | yes |
| The home owner, in the app | yes | yes |
| Other household members, in the app | yes | no |

<div class="callout-info">

**The valve can be slow to answer.** It saves its battery by checking in about **every 15 minutes**. Until then you see **Closing…** or **Opening…**. If it has not answered after 20 minutes you see **Valve not changed**: check the valve has power, then try again.

</div>

<div class="callout-warning">

The app reaches the valve through the wall panel. If the panel is offline, nothing is sent: try again when it is back online.

</div>

# 9. The Floconnex app

## 9.1 Tabs

The tabs at the bottom (Figure 17, 4):

- **Home:** your home's status, water and energy today, and any alert.
- **Water:** the valve, the leak sensors and water use.
- **Energy:** electricity use now and today's cost.
- **Activity:** what happened and when.
- **Settings:** your account, your home, household, devices and notifications.

## 9.2 Share your home

Up to **10 people** can share a home.

1. The other person installs the Floconnex app, creates an account and sends you their **username**. They should **not** tap *Set up a new home*.
2. You (the owner) open **Settings › Household › Invite someone**, type the username, tap **Find** and add them.
3. Their app opens your home within a few seconds.

Members see everything and can close the valve, but cannot open it, invite people or change settings.

## 9.3 Software updates

When a new version is ready for your panel, the app shows **Update available** in **Settings › Devices**. The owner taps **Install now** (or **Later**).

On the panel itself: **Home › Settings › About this panel** (Figure 9, 8) **› Check for updates › Download and install**.

<div class="callout-warning">

During an update the panel shows *Updating software. Do not unplug.*, then **the screen turns off for about 3 to 10 minutes**. This is normal. Keep the panel plugged in: it restarts by itself on the new version.

</div>

# 10. Panel settings

Open **Home › Settings** (section 6.2). What each part does:

- **Account** (Figure 9, 1): your name, your home and this panel; help and privacy.
- **System configuration** (Figure 9, 2): the devices in your kit with their battery, and which tiles show on Home.
- **Notifications** (Figure 9, 3): leak alerts, severe weather, weekly report.
- **Home** (Figure 9, 4): address, household, linked devices, and **About this panel** (Figure 9, 8): the panel's version and software updates.
- **Rates** (Figure 9, 5): electricity and water prices, used for the cost figures.
- **Display** (Figure 9, 6): light or dark theme, °C or °F, text size.
- **Time & location** (Figure 10, 1): time zone, and your home's location, used by the app and the weather.
- **Wi-Fi** (Figure 10, 2): the network the panel uses. **Change network** if your Wi-Fi changes.

<div class="callout-warning">

Do not use **Factory reset** unless support asks you to. It erases the panel's Wi-Fi **and all its sensors and the valve**. Until they are added again, the panel raises **no leak alert**.

</div>

# 11. Batteries and devices offline

The sensors and the valve run on batteries. The panel shows each battery in **percent**: in **Settings › System configuration**, on the **Water** page next to each leak sensor, and in the app.

| Battery | What you see | What to do |
|---|---|---|
| **Above 20 %** | Normal | Nothing. |
| **20 % or less: low** | The bar at the bottom of Home names the device, for example *Water meter battery low (15 %)*, and **Insights** lists it. | Plan a new battery soon [TBC-21: who replaces batteries]. |
| **10 % or less: critical** (leak sensor or valve) | Home shows **Battery almost empty** · *Replace it now*. | Replace the battery now: a leak sensor or valve with a flat battery cannot protect your home. |

![max800px](img/fig/panel-battery-low.png)

*Figure 19: A battery is low.* 1 = the device and its battery, in the bar at the bottom of Home.

![max800px](img/fig/panel-battery-critical.png)

*Figure 20: A leak sensor or valve battery is almost empty.* 1 = **Battery almost empty** · *Replace it now*.

To see every battery: **Home › Settings › System configuration**, then the arrow on **Water** or **Electrical**, then **All water devices**.

The message goes away by itself once the battery reports more than 20 % again. The full table of battery levels is in the *Appendix* at the end of this guide.

- A device that stops reporting shows as **Offline**. Check it is still in place, then contact support. Do not open it.
- `--` on the panel means *no value yet*, never zero.

# 12. Looking after your kit

- Wipe the panel with a soft, dry cloth.
- Do not cover or paint the leak sensors, and do not leave them standing in water.
- Do not open the panel, the sensors or the valve.

# 13. Getting help

[TBC-10: support name, email, phone and hours]

Please give the name of your home in the app, what happened and when, and a photo of the panel screen if you can.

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
