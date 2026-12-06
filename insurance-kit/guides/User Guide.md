# Allianz Home User Guide

Allianz Home watches your home's water, energy and weather, and acts quickly when water escapes. This guide explains the wall panel and the Allianz Home app for everyday use, and what to do when there is a leak.

::: {.callout-info}
**Pre-PoC trial.** Your kit is trial equipment and the software is updated during the trial. Some screens may look a little different from the pictures here. Your feedback helps shape the final product: please tell us what is unclear or does not work (see *Getting help*).
:::

# 1. How your kit works

| Part | Where it is | What it does |
|---|---|---|
| **Wall panel** | Inside, near a power point | The heart of the kit. It receives every sensor by radio, decides when there is a leak, sounds the alarm and closes the valve. It sends your home's data to the app over Wi-Fi. |
| **Leak sensor** | On the floor where a leak is likely | Tells the panel within seconds when it gets wet. |
| **Water meter sensor** | On your water meter | Measures how much water your home uses. |
| **Electricity meter sensor** | On your electricity meter | Measures how much energy your home uses. |
| **Shut-off valve** | Next to the panel (trial demonstration mode) | Closes when the panel detects a leak. In the trial it is not connected to your pipes. |
| **Allianz Home app** | Your Android phone | Alerts you anywhere, shows your home and lets you open or close the valve. |

::: {.callout-warning}
Leak detection and automatic valve closing happen **on the wall panel**. Keep the panel plugged in and switched on at all times. If it has no power, it cannot protect your home.
:::

# 2. The wall panel

## 2.1 Home screen

![lcd](img/lcd/light-01-home.png)

- **Top:** the Allianz logo, a greeting with the date and time, and the **settings** button (gear, top right).
- **Four tiles:** **Weather**, **Water**, **Electrical** and **Analysis**. Each shows a status, its main value and a short note. Tap a tile to open its page.
- **Insights:** recent changes in your home, newest first.
- **Banner at the bottom:** *Your home is protected* when everything is normal.

## 2.2 Moving around

- Tap a tile on Home to open that page.
- On any page, tap the **back arrow** (top left) to return, or use the buttons on the left edge to jump between pages.
- Tap the **settings** button (top right) on any page to open Settings.
- After a while without a touch, the panel dims and then shows a clock. Touch it to wake it up.

![lcd](img/lcd/idle-light.png)

## 2.3 Water page

![lcd](img/lcd/light-03-water.png)

- **Used today:** litres used today against a daily target.
- **Shut-off valve:** **Open** (green) or **Closed** (red), and the button to change it.
- **Leak sensors:** each sensor's room, battery and state: **Dry**, or **Leak** with a red dot.
- **Charts and costs:** water use hour by hour, this month's use and its estimated cost.

## 2.4 Electrical, Weather and Analysis

- **Electrical:** power your home is using now, today's use and cost.
- **Weather:** the forecast for your address, with severe weather warnings.
- **Analysis:** a home health score out of 100 and your water and energy use by day, week, month or year.

::: {.callout-info}
In the trial, some values (for example weather, rates and the health score) may show "--" or sample values while those services are being connected.
:::

## 2.5 Messages

Short messages drop in at the top of the screen: a green tick (done), an amber triangle (warning), a red cross (failed) or a blue "i" (information). They go by themselves after a few seconds. Touch a message to close it sooner.

![lcd](img/lcd/toast-icon-warn-light.png)

# 3. When a leak is detected

## 3.1 What happens

When a leak sensor gets wet, within about a minute:

1. The wall panel wakes up, shows a red **Leak detected** card with the room name on any page, and sounds an alarm tone [TBC-12]. The Home banner reads *Water leak detected*.
2. Your phone gets a **leak alert**, even if you are away from home.
3. The panel tells the **shut-off valve** to close, by itself. The valve card shows **Closing…**, then **Closed** once the valve confirms. The valve checks in with the panel every few minutes, so this can take **up to about 15 minutes**.

![lcd](img/lcd/leak-toast-real.png)

<img src="img/app/D1-lock-screen-critical-alert.png">

<img src="img/app/D2-leak-alert.png">

**Closing the valve from the app.** On the app's Home, the red card has **Close water valve**. It opens *Water leak detected*: **hold "Hold to close water valve" for 1 second**. The app then shows *Water stopped*, the next steps, and **Open the valve again**.

![App: leak card, hold to close, water stopped](img/flows/app-leak-hold-to-close.jpg)

## 3.2 What to do

1. **Touch the panel** to silence the alarm.
2. Tap **View water** on the card to see which sensor is wet.
3. **Go and check the area** named on the card. Look for water on the floor, a dripping pipe, the washing machine hose or the hot water system.
4. If there is a real leak:
    - keep the water off and call a plumber;
    - move valuables and electrical items away from the water;
    - make a note of the time and take photos; report it as part of the trial (see *Getting help*).
5. If it was a false alarm (for example a mop or a spilled glass), dry the sensor and put it back.
6. When the sensor is dry, the panel shows a green **Leak stopped** card for a few seconds and the app goes back to *protected*.
7. Open the valve again (section 4). Only the **home owner** can open it from the app.

::: {.callout-danger}
If water is near power points, appliances or the switchboard, keep away from it and call an electrician or emergency services. Your safety comes first.
:::

# 4. Opening and closing the valve

You can open or close the valve at any time, from the panel or from the app.

**On the wall panel**

1. Open the **Water** page.
2. Tap **Close valve** or **Open valve**.
3. The card shows **Closing…** or **Opening…** until the valve confirms, then **Closed** or **Open**.

![lcd](img/lcd/light-04-water-valve-closed.png)

**In the app**

1. On **Home** or **Water**, find **Main water valve**.
2. To close: tap **Close**, then **Close valve** on *Close the main water valve?*.
3. To open: tap **Open**. There is no second question.

<img src="img/app/C1-water.png">

<img src="img/app/C2-close-valve-sheet.png">

| Who | Close the valve | Open the valve |
|---|---|---|
| Anyone at the wall panel | yes | yes |
| Home owner, in the app | yes | yes |
| Other household members, in the app | yes | no: *only the home owner can turn water back on* |

::: {.callout-info}
**The valve is slow to answer on purpose.** It saves its battery by checking in with the panel every few minutes, **up to about 15 minutes**. Until then the panel shows **Closing…** / **Opening…** and the app *waiting for the panel*. Both always show the position the valve **reported**, not the one you asked for.

If the valve does not answer in about 20 minutes, the panel and the app show **Valve not changed**. Check that the valve is switched on, then try again.
:::

::: {.callout-warning}
The app can only reach the valve through the wall panel. If the panel is offline, the app says *The wall panel is offline, so nothing was sent.* The command is **not** kept for later: try again when the panel is back online.
:::

# 5. The Allianz Home app

<img src="img/app/B1-home.png">

<img src="img/app/C3b-water-valve-closed.png">

- **Home:** your home's status, water and energy today, and any active alert.
- **Water:** the valve, the leak sensors and water use.
- **Energy:** electricity use and cost.
- **Settings:** your account, your home, household members and notifications.

**Notifications.** Keep *Leak and valve alerts* turned on. If you turned them off, go to your phone's **Settings › Apps › Allianz Home › Notifications**.

**Sharing your home.** Up to 10 people can share a home.

1. The other person installs the app, creates their own account, and sends you their **username** (the app shows it on *You are not in a home yet*, with **Copy**). They should **not** tap *Set up a new home*.
2. You (the owner) open **Settings › Household › Invite someone**, type the exact username, tap **Find**, check the name, then **Add as Member**.
3. Their app opens your home by itself within a few seconds.

Members see everything and can close the valve, but cannot open it, invite people or change settings.

**If the wall panel is offline** (no power or no Wi-Fi), the app says *Wall panel offline since …* and shows the last known data. Leak alarms and the valve still work **on the panel**, but the phone gets no new alerts until the panel is back.

**Forgot your password?** There is no password reset in the app during the trial. Contact trial support.

# 6. Batteries and devices offline

- The sensors and the valve run on batteries that last for the whole trial.
- The panel shows each device's battery on **System configuration** (**settings › System configuration**). A red battery means it is low: contact trial support.
- If a device stops reporting, the app shows it as **Offline** in **Settings › Devices** after about 15 minutes. Check it is still in place and contact trial support. Do not try to open a sensor or pair it again yourself.
- `--` on the panel (or `–` in the app) means *no value yet*, never zero.

# 7. Panel settings

Open **settings** on the panel.

- **Display:** Light or Dark theme, °C or °F, and Standard or Large text.
- **Time & location:** time zone (Sydney by default).
- **Wi-Fi:** the network the panel uses, and **Change network** if your Wi-Fi changes.
- **System configuration:** the devices in your kit, and which systems show on Home.

![lcd](img/lcd/light-13-settings-bottom.png)

::: {.callout-warning}
Do not use **Factory reset** (hold 3 seconds in panel settings) during the trial unless trial support asks you to. It erases the panel's Wi-Fi **and all its sensors and the valve**. Until the trial team adds them again, the panel raises **no leak alarm** and cannot close the valve.
:::

**Reset app** in the app's settings is different: it only signs you out and clears the app on that phone. It does not change the panel or your home.

# 8. Looking after your kit

- Keep the panel clean and dry. Wipe the screen with a soft, dry cloth.
- Do not paint over or cover the leak sensor, and do not leave it standing in water.
- Do not open the panel, the sensors or the valve.
- At the end of the trial, trial support will tell you how to return the kit.

# 9. Getting help

Trial support is run by **Jonathan** and **Tom** at Nube iO.

- Email: [TBC-10]
- Phone: [TBC-10]
- Hours: Monday to Friday, 9 am to 5 pm (AEST)

When you contact us, please give the name of your home in the app, what happened and when, and a photo of the panel screen if you can.
