---
sidebar_position: 2
---

# Floconnex User Guide

Floconnex watches your home's water and energy, and tells you quickly when water escapes. This guide is for the household: setting up the **Floconnex** app, using the wall panel every day, and what to do when there is a leak.

| App | For | Guide |
|---|---|---|
| **Floconnex** | You, the household: alerts, valve control and everyday use | This guide |
| **Floconnex Installer** | Your installer only: sets up the panel and its devices | *Floconnex Installer Guide* |

You only need the **Floconnex** app. Inside the app, its name reads *Floconnex Home*.

If your kit is not installed yet, start with the *Floconnex Installer Guide*.

<div class="callout-info">

**Screens may differ slightly.** Floconnex software is updated over time. If a screen looks a little different from this guide, carry on, and tell us about it (see *Getting help*).

</div>

# 1. How your kit works

| Part | Where it is | What it does |
|---|---|---|
| **Wall panel** | Inside, near a power point | The heart of the kit. It receives every sensor by radio, decides when there is a leak, shows the alert and controls the valve. It sends your home's data to the app over Wi-Fi. |
| **Leak sensors** | On the floor where a leak is likely | Tell the panel quickly when they get wet. |
| **Water meter sensor** | On your water meter | Measures how much water your home uses. |
| **Electricity meter sensor** | On your electricity meter | Measures how much energy your home uses. |
| **Shut-off valve** | On your water supply | Closes the water supply when told to by the panel or the app. |
| **Floconnex app** | Your phone | Alerts you anywhere, shows your home and lets you open or close the valve. |

<div class="callout-warning">

Leak detection happens **on the wall panel**. Keep the panel plugged in and switched on at all times. Without power it cannot protect your home.

</div>

# 2. Get started with the app

## 2.1 Install the app

Install the **Floconnex** app on your phone [TBC-04: Google Play / App Store links and QR codes]. Do not install *Floconnex Installer*: that app is for installers.

## 2.2 Create your account

1. Open the app. On the welcome screen, tap **Get started**.

<img src={require("./img/app/fx-welcome.png").default} width="300" />

2. Fill in **Your name**, **Username**, **Email**, **Password** and **Confirm password**.
3. We email you a **6-digit code**. Type it in the app to confirm your email.

<img src={require("./img/app/fx-create-account.png").default} width="300" />

Already have an account? Tap **I already have an account** and sign in with your username (or email) and password.

## 2.3 Allow leak alerts

1. The app asks to send you notifications: **Get leak alerts even on silent**. Tap **Allow notifications**.
2. Keep leak and valve alerts turned on. This is how you hear about a leak when you are away from home.

<img src={require("./img/app/A5-allow-alerts.png").default} width="300" />

<div class="callout-warning">

If you tap **Not now**, you will not get leak alerts on your phone. You can turn them on later in your phone's settings for the Floconnex app.

</div>

## 2.4 Set up your home and link the wall panel

You need the **6-digit code** on the wall panel. The panel shows it at the end of its first setup, or at any time in **Settings › Home** on the panel.

1. The app says **Welcome**. Tap **Set up a new home**.
    - If your installer gave you a hand-over code, tap **I have a handover code** instead [TBC-20].
2. **Your home:** type a **Home name** (for example *Smith house*), then tap **Continue**. Your home's location comes from the wall panel, so you do not type it here.
3. **Link your wall panel:** type the 6 digits shown on the panel, or tap **Scan QR code** and point the camera at the panel. Tap **Link panel**.

<img src={require("./img/app/03-step2-link.png").default} width="300" />

4. Within a few seconds the panel shows that it is linked to your home and opens its Home screen.

![max800px](img/lcd/fx-linked.png)

5. **Name your panel:** type a name or tap a suggestion (*Living room*, *Kitchen*, …), then **Continue**.
6. **Invite your household:** add people now, or tap **Skip for now** (see section 6.2).

| If the app says | Do this |
|---|---|
| The code is not right | Read the code on the panel again. A panel that has just connected can take a minute before its code works. |
| The code ran out | Type the new code shown on the panel. A new code appears every 10 minutes. |
| The panel is not connected | Check the panel's power and Wi-Fi, then type the code it shows. |

Only the person who sets up the home (the **owner**) can link a panel.

# 3. The wall panel

## 3.1 Home screen

![max800px](img/lcd/fx-home.png)

- **Top:** the Floconnex logo, a greeting with the date and time, and the **settings** button (gear, top right).
- **Tiles:** **Weather**, **Water**, **Electrical** and **Analysis**. Each shows a status and its main value. Tap a tile to open its page.
- **Insights:** recent changes in your home, newest first.
- **Banner at the bottom:** *Your home is protected* when everything is normal.

## 3.2 Moving around

- Tap a tile on Home to open that page. Tap the **back arrow** (top left) to return.
- Tap the **settings** button (top right) on any page to open Settings.
- Pull down from the top edge for **Quick settings**: Wi-Fi, Leak auto-close, Theme, Text size, brightness and more.
- After a while without a touch, the panel dims and shows a clock. Touch it to wake it up.

![max800px](img/lcd/fx-standby.png)

## 3.3 Water page

![max800px](img/lcd/light-03-water.png)

- **Used today:** litres used today.
- **Shut-off valve:** **Open** or **Closed**, and the button to change it.
- **Leak sensors:** each sensor's room, battery and state: **Dry**, or **Leak**.
- **Charts and costs:** water use over time and its estimated cost.

## 3.4 Electrical, Weather and Analysis

- **Electrical:** power your home is using now, and today's use and cost.
- **Weather:** the forecast for your home's location, with severe weather warnings.
- **Analysis:** a home health score out of 100 and your water and energy use by day, week, month or year.

## 3.5 Messages

Short messages drop in at the top of the screen: a green tick (done), an amber triangle (warning), a red cross (failed) or a blue "i" (information). They go by themselves after a few seconds. Touch a message to close it sooner.

![max800px](img/lcd/toast-icon-warn-light.png)

# 4. When a leak is detected

## 4.1 What happens

When a leak sensor gets wet, within about a minute:

1. The wall panel wakes up and shows a red **Leak detected** card with the room name, on any page.
2. Every phone in your household gets a **leak alert**, even when you are away from home.
3. **The valve:**
    - **By default the valve does not close by itself.** You decide: close it from the panel or the app (section 5).
    - If your installer turned on **Close valves automatically**, the panel closes the valve for you. The valve card shows **Closing…**, then **Closed** once the valve confirms. This can take **up to about 15 minutes**.

![max800px](img/lcd/leak-toast-real.png)

<img src={require("./img/app/fx-leak-detected.png").default} width="300" />

<div class="callout-info">

The wall panel has **no speaker**: there is no alarm sound. Keep leak alerts allowed on your phone.

</div>

## 4.2 What to do

1. Tap **View water** on the panel's card to see which sensor is wet.
2. **Close the valve** if it is not closed already (section 5).
3. **Go and check the area** named on the card. Look for water on the floor, a dripping pipe, the washing machine hose or the hot water system.
4. If there is a real leak:
    - keep the water off and call a plumber;
    - move valuables and electrical items away from the water;
    - note the time and take photos for your insurer.
5. If it was a false alarm (a mop or a spilled glass), dry the sensor and put it back.
6. When the sensor is dry, the panel shows **Leak stopped**. Tap **Acknowledge**.
7. Open the valve again (section 5). The valve **never reopens by itself**.

<div class="callout-danger">

If water is near power points, appliances or the switchboard, keep away from it and call an electrician or emergency services. Your safety comes first.

</div>

# 5. Opening and closing the valve

**On the wall panel**

1. Open the **Water** page.
2. Tap **Close valve** or **Open valve**.
3. The card shows **Closing…** or **Opening…** until the valve confirms, then **Closed** or **Open**.

![max800px](img/lcd/fx-valve-closed.png)

**In the app**

1. On **Home** or **Water**, find **Main water valve**.
2. To close: tap **Close**, then **Close valve** to confirm.
3. To open: tap **Open**. There is no second question.

<img src={require("./img/app/C2-close-valve-sheet.png").default} width="300" />

| Who | Close the valve | Open the valve |
|---|---|---|
| Anyone at the wall panel | yes | yes |
| Home owner, in the app | yes | yes |
| Other household members, in the app | yes | no: only the owner can turn the water back on from the app |

<div class="callout-info">

**The valve is slow to answer on purpose.** It saves its battery by checking in with the panel about **every 15 minutes**. Until then the panel shows **Closing…** or **Opening…**. The panel and the app always show the position the valve **reported**, not the one you asked for. If the valve has not answered after 20 minutes, you see **Valve not changed**: check that the valve has power, then try again.

</div>

<div class="callout-warning">

The app reaches the valve through the wall panel. If the panel is offline, nothing is sent, and the command is **not** kept for later: try again when the panel is back online.

</div>

# 6. The Floconnex app

<img src={require("./img/app/B1-home.png").default} width="300" />

## 6.1 Tabs

- **Home:** your home's status, water and energy today, and any active alert.
- **Water:** the valve, the leak sensors and water use.
- **Energy:** electricity use now, today's peak and cost.
- **Activity:** what happened and when: alerts, valve changes, devices.
- **Settings:** your account, your home, household, devices and notifications.

## 6.2 Sharing your home

Up to **10 people** can share a home.

1. The other person installs the app and creates their own account, then sends you their **username**. They should **not** tap *Set up a new home*.
2. You (the owner) open **Settings › Household › Invite someone**, type the exact username, tap **Find**, check the name, and add them.
3. Their app opens your home by itself within a few seconds.

Members see everything and can close the valve, but cannot open it, invite people or change settings.

## 6.3 If the wall panel is offline

If the panel has no power or no Wi-Fi, the app says the panel is offline and shows the last known data. The panel still detects leaks and controls the valve, but phones get no new alerts until it is back online.

## 6.4 Software updates

When a new version is available for your panel, the app shows **Update available** in **Settings › Devices**. The owner can tap **Install now**, or **Later**. Keep the panel powered while it updates.

# 7. Batteries and devices offline

- The sensors and the valve run on batteries.
- The panel shows each device's battery in **Settings › System configuration**. A red battery means it is low [TBC-21: who replaces batteries].
- If a device stops reporting, it shows as **Offline**. Check that it is still in place, then contact support. Do not open a sensor or pair it again yourself.
- `--` on the panel means *no value yet*, never zero.

# 8. Panel settings

Open **settings** on the panel.

- **Home:** your address and household, linked devices, and the link code for the app.
- **Notifications:** leak alerts, severe weather warnings and the weekly usage report.
- **Rates:** electricity and water prices, and your billing cycle, used for the cost figures.
- **Display:** theme, temperature unit and text size.
- **Time & location:** time zone, date and time, and your home's **location**. The app and the weather forecast use the location set here.
- **Wi-Fi:** the network the panel uses. Change it here if your Wi-Fi changes.
- **About:** the panel's version, **Software update**, and help.

![max800px](img/lcd/fx-settings.png)

<div class="callout-warning">

Do not use **Factory reset** (hold 3 seconds) unless support asks you to. It erases the panel's Wi-Fi and **all its sensors and the valve**. Until they are added again, the panel raises **no leak alert** and cannot control the valve.

</div>

# 9. Looking after your kit

- Keep the panel clean and dry. Wipe the screen with a soft, dry cloth.
- Do not cover or paint over the leak sensors, and do not leave them standing in water.
- Do not open the panel, the sensors or the valve.

# 10. Getting help

[TBC-10: support name, email, phone and hours]

When you contact us, please give the name of your home in the app, what happened and when, and a photo of the panel screen if you can.
