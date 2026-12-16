---
sidebar_position: 1
---

# Floconnex Installer Guide

Use this guide to install a Floconnex kit and hand it over to the household. Follow the steps in order. The numbers on each picture match the numbers in the steps.

| You are | Read |
|---|---|
| **A professional installer** | Every section. |
| **A household with a ready-paired kit** | Sections 1 to 4 and 9 to 13. Skip the sections marked **Installer only**. |

You use two apps. The **Floconnex Installer** app is for you, the installer. The household uses the **Floconnex** app; its own screens call it **Floconnex Home**.

## At a glance

<div class="glance">

1. **Power** the wall panel.
2. **Set up** the panel: Wi-Fi and time zone.
3. **Connect** the Floconnex Installer app and set the radio channel.
4. **Add** the sensors and the valve.
5. **Fit** the sensors and test a leak.
6. **Hand over**: the household links the Floconnex app.

</div>

# 1. Check the box

| Item | What it does |
|---|---|
| Wall panel | Shows water, energy and alerts. Talks to the sensors and the valve by radio. |
| USB power adaptor and cable | Powers the wall panel. |
| Water meter sensor | Counts the water the home uses. |
| Energy meter sensor | Reads the flashing light on the electricity meter. |
| Leak sensors | Raise an alert when they get wet. |
| Main water valve | Closes the water supply when told to. |

If something is missing, contact support before you start.

## 1.1 Know your devices

The sensors and the valve talk to the panel by radio (LoRa). Each one has a **label with a QR code**. The **LoRa address** is printed under the QR code: 8 characters, digits 0 to 9 and letters A to F, such as `A1C0B2D3`. You type or scan it when you add the device.

To **connect** a sensor to the panel, hold its button for **3 seconds** (not a short press). On the **leak sensor** the button is **SET**, in the middle of its base: turn the sensor over, no cover to open. On the **water meter** and **energy meter sensors** the button is **USR**, inside the cover (4 screws). The sensor then searches the radio channels until it finds the panel, and its blue light blinks when it sends. Close a meter's cover again once the panel shows it as added. After that, a sensor reports by itself about every 2 minutes; nobody needs to open it. The main water valve has its own steps (table).

| Device | Where it goes | To connect it | Reports by itself |
|---|---|---|---|
| **Leak sensor** | Flat on the floor, where water would collect. | Turn it over, hold **SET** (middle of the base) for 3 s. | About every 2 minutes, and at once when it gets wet or dry. |
| **Water meter sensor** | Clipped onto the water meter. It counts the meter's pulses. | Open the cover, hold **USR** for 3 s, close the cover once added. | About every 2 minutes. |
| **Energy meter sensor** | Over the blinking light (LED) of the electricity meter. | Open the cover, hold **USR** for 3 s, close the cover once added. | About every 2 minutes. |
| **Main water valve** | On the main water pipe. A licensed plumber fits it. | New valve: it wakes about every minute and connects by itself; just wait. Valve used on a panel before: set it to OFF (0 %), then hold **OFF** 1 s, twice. | About every 15 minutes. A command waits for its next report. |

![The four devices, the button to hold and how often they report.](img/fig/device-lineup.png)

*Figure @device-lineup: Your devices.* How to connect each one, and how often it reports by itself.


# 2. Before you start

- The home's **Wi-Fi name and password**. The panel uses **2.4 GHz** Wi-Fi only. Most routers offer a 2.4 GHz network; a network that is 5 GHz only does not work.
- A **power point** near where the panel will go.
- Access to the **water meter** and the **electricity meter**.
- **Installer only:** a phone with the **Floconnex Installer** app, on the **same Wi-Fi network** as the panel, and the panel's **Installer card** from the box. It holds the Panel ID and the panel's own installer password.

![The Installer card.](img/fig/installer-card.png)

*Figure @installer-card: The Installer card.* The QR code and the Panel ID; the installer password under the peel strip. Keep the card with your job records; do not leave it in the home.

<div class="callout-danger">

**Warning:** Fitting the main water valve to the pipes is plumbing work. Only a licensed plumber may do it.

</div>

# 3. Power the wall panel

About 2 minutes.

1. **Choose a spot.** Indoors, at about 1.5 m, near a power point, out of direct sun, where the household passes often and a phone shows at least two Wi-Fi bars on the 2.4 GHz network. Not on or inside a metal box, not inside a cupboard.
2. **Mount the panel on the wall, or stand it on a shelf**.

![Where to put the panel.](img/fig/panel-placement.png)

*Figure @placement: Where to put the panel.* The sensors and the valve can be up to about 30 m away indoors, through 2 to 3 walls. Section 10.1 checks the signal of each one.

3. **Plug in the USB cable and switch on the power point.** The panel shows the Floconnex logo for a few seconds.

![The panel starting.](img/fig/panel-splash.png)

*Figure @splash: The panel starting.*

<div class="callout-warning">

**Important:** The panel has no battery. Keep it plugged in. Without power it cannot raise a leak alert or close the valve.

</div>

# 4. Set up the panel on its screen

About 5 minutes. You need the Wi-Fi name and password.

A new panel shows **Welcome › Wi-Fi › Time zone › Link to the app**. A panel set up by the factory then waits on **Finish setting up this panel** until the installer has finished (sections 5 to 7).

## 4.1 Start

1. **Tap Start.** The Wi-Fi screen opens.

![Welcome screen with the Start button.](img/fig/panel-welcome.png)

*Figure @welcome: Welcome.* 1 = **Start**.

<div class="callout-info">

**Note:** If the panel shows **Almost ready** ("This panel is still being set up by Floconnex. Please contact your installer. There is nothing you need to do."), it was not set up by the factory. It has no buttons. Contact support with the **Panel ID** on the screen.

</div>

## 4.2 Join the Wi-Fi

1. **Tap the home's network.** The strongest networks are at the top.

![The list of Wi-Fi networks.](img/fig/panel-wifi-list.png)

*Figure @wifi-list: Choose your home network.* 1 = the home's network. 2 = **Set up later**.

2. **Tap the Password field, type the password and tap Join.**

![The password field and the keyboard.](img/fig/panel-wifi-password.png)

*Figure @wifi-password: Type the password.* 1 = **Password**. 2 = **Join**.

3. **Wait for Connected, then tap Continue.** This can take up to a minute.

![The panel is connected.](img/fig/panel-wifi-joined.png)

*Figure @wifi-joined: Connected.* 1 = **Connected**. 2 = **Continue**.

No Wi-Fi yet? Tap **Set up later** (Figure @wifi-list, 2). The panel still detects leaks, but phones get no alerts, and **Finish setting up this panel** asks you to **Connect to Wi-Fi first**. Join later in **Settings › Wi-Fi**.

#### If something goes wrong

| What you see | What to do |
|---|---|
| *Wrong password. Enter it again.* | Type the password again. Check upper and lower case. |
| *Network not found. Move closer to the router.* | Move the panel closer, or pick another network. |
| *Could not join. Check the router and try again.* | Restart the router, then try again. |
| *No internet. Check the router.* | The panel joined, but the router has no internet. Check it on another device. |
| *No Wi-Fi networks found* | Move closer to the router, check that it is switched on, then tap **Scan again**. |

## 4.3 Check the time zone

1. **Tap Confirm** if the time zone is right, or if it shows **Not set** (the home's zone is set when the app is linked). To choose the city now, **tap Change**, pick it, then tap **Confirm**. **Link to the app** opens.

![The time zone screen.](img/fig/panel-setup-zone.png)

*Figure @zone: Time zone.* 1 = **Confirm**. 2 = **Change**.

## 4.4 Link to the app, or set up later

The panel shows a 6-digit code for the household's Floconnex app.

![Link to the app during the first setup.](img/fig/panel-link-setup.png)

*Figure @link-setup: Link to the app (Step 4 of 4).* 1 = the 6-digit code. 2 = the same code as a QR code. 3 = time left; a new code comes every 10 minutes. 4 = **Set up later**.

- **Household with a ready-paired kit:** leave the panel on this screen and follow *Link your wall panel* in the *Floconnex User Guide*. The setup ends when the panel says **Linked**. Then go to section 9.
- **Installer:** tap **Set up later** (4). The household links the panel at hand-over (section 13).

#### If something goes wrong

| What you see | What to do |
|---|---|
| *No connection* · "Connect the panel to Wi-Fi to show a code." | Join Wi-Fi first (section 4.2). |
| *Cannot reach the cloud* | Check the router, then tap **Retry now**. |
| *No internet* | Check the router, then tap **Retry now**. |
| *The cloud refused this panel* | The panel's security certificate was not accepted. Contact support with the **Panel ID**. |
| *This panel is not ready to link yet* | The panel was not set up by the factory. Tap **Set up later** and contact support with the **Panel ID**. |

![Cannot reach the cloud.](img/fig/panel-link-cloud.png)

*Figure @link-cloud: Cannot reach the cloud.* 1 = what is wrong. 2 = **Change Wi-Fi**. 3 = **Retry now**.

## 4.5 Installer only: Scan with the Installer app

After **Set up later**, the panel shows this screen once, while the installer part is not done.

1. **Scan the QR code with the Floconnex Installer app** (section 5.3), **or tap Skip for now.** **Finish setting up this panel** opens next.

![Scan with the Installer app, first setup.](img/fig/panel-installer-qr-setup.png)

*Figure @qr-setup: Scan with the Installer app.* 1 = QR code (hidden in this picture). 2 = *Waiting for the installer*. 3 = **Skip for now**.

The card next to the QR code shows the **Panel ID**, the username `installer` and whether the password is the *Default* one. Later, the same screen opens from **Settings › Installer access**, with **Close** instead of **Skip for now**.

## 4.6 Finish setting up this panel

The panel waits here until the radio channel is set and the devices are added.

1. **Tap Show what the installer needs** to see the missing steps and the Panel ID. **OK** closes the list.
2. **Tap Continue to Home** to use the panel meanwhile.

![Finish setting up this panel.](img/fig/panel-setup-ready.png)

*Figure @setup-ready: Finish setting up this panel.* 1 = **Show what the installer needs**. 2 = **Continue to Home**. 3 = **Panel ID** (hidden in this picture). 4 = **Setup steps**.

The **Setup steps** list (4) shows each step as **Done**, **Needed** or **Waiting**. On a panel from the factory, *Wi-Fi connected* and *Cloud identity* are **Done**; *Radio frequency* and *Link your phone* are **Needed**; *Add devices* is **Waiting** until the channel is set.

3. **To come back here, tap the bar at the bottom of Home.**

![Home while setup is not finished.](img/fig/panel-home-setup-not-finished.png)

*Figure @home-setup: Home.* 1 = *Setup not finished · An installer needs to finish setup · Tap to see*.

After a restart the panel starts on **Finish setting up this panel** until the installer has finished.

# 5. Installer only: connect the Floconnex Installer app

About 5 minutes. You need the phone on the panel's Wi-Fi network.

## 5.1 Find Settings on the panel

1. **On Home, tap Settings** (the gear, top right).

![Home with the Settings button.](img/fig/panel-home-to-settings.png)

*Figure @to-settings: Home.* 1 = **Settings**.

2. **To see more of Settings, swipe up on the right-hand column.**

![Settings, first screen.](img/fig/panel-settings-top.png)

*Figure @settings-top: Settings.* 1 = **Account**. 2 = **System configuration**. 3 = **About this panel**. 4 = swipe up here.

![Settings, scrolled down.](img/fig/panel-settings-bottom.png)

*Figure @settings-bottom: Settings, scrolled down.* 1 = **Time & location**. 2 = **Wi-Fi**. 3 = **Installer access**.

The full map of Settings is in *Appendix B*.

## 5.2 Open Installer access

1. **In Settings, swipe up and tap Installer access** (Figure @settings-bottom, 3).

![Installer access.](img/fig/panel-installer-qr.png)

*Figure @installer-qr: Installer access.* 1 = QR code (hidden in this picture). 2 = **Panel ID** (hidden). 3 = **Password**: *Set by installer* or *Default*. 4 = **Close**.

The card also shows the username, `installer`. Leave the panel on this screen while you log in. When you are done, **tap Close**: Settings opens again at the same place.

## 5.3 Log in from the app

1. **Install and open Floconnex Installer** from Google Play, with the invitation link Floconnex sends to your company. It needs Android 9 or later. Allow the camera when asked.
2. **Find your panel and tap Connect.** **Find your panel** lists the panels found on your network.

![Find your panel.](img/fig/inst-find-gateway.png)

*Figure @find-gateway: Find your panel.* 1 = the panel's name and Panel ID. 2 = **Connect**. 3 = **Address**. 4 = **Scan label QR**.

3. **Tap Scan the panel QR and scan the code on the panel** (Figure @installer-qr, 1). While the panel has its default password, the code fills in everything. Otherwise type the **Installer password** from your hand-over sheet.

<img src={require("./img/fig/inst-login.png").default} width="240" alt="Log in to the panel." />

*Figure @login: Log in.* 1 = **Username** (`installer`). 2 = **Installer password**. 3 = **Scan the panel QR**. 4 = **Log in**.

The app says *Enter the installer password of this panel. The app connects over the local Wi-Fi.* The password is on your hand-over sheet.

4. **Tap Log in, then Open panel** when the app shows **Verified**.

<img src={require("./img/fig/inst-verified.png").default} width="240" alt="Verified." />

*Figure @verified: Verified.* 1 = **Verified**. 2 = **Open panel**.

5. **Name the panel** the first time you open it: type a name the household knows, or tap a suggestion, then tap **Save**. The name shows on the panel and in the Floconnex app. **Later** skips it; you can rename the panel any time in **Manage** (section 6.4).

![Name this panel.](img/fig/inst-name-panel.png)

*Figure @name-panel: Name this panel.* 1 = **Panel name**. 2 = suggestions. 3 = **Later**. 4 = **Save**.

<div class="callout-warning">

**Important:** The phone must be on the same Wi-Fi network as the panel. The app finds panels on the local network only. A guest network, a second router or mobile data hides the panel.

</div>

#### If something goes wrong

| What you see | What to do |
|---|---|
| The panel is not in the list, or *Panels are found on the site network: join the panel's Wi-Fi, or type its address.* | Join the panel's Wi-Fi (**Settings › Wi-Fi** on the panel), then tap **Scan label QR** and scan the panel's code again. Still missing: tap **Address**. |
| *No installer password* · "This panel has no installer password yet, so the app cannot log in to it. Set one on the wall panel first." | Read the password on the panel's **Installer card**. Card missing: contact Floconnex support with the Panel ID. |
| *The panel did not accept this password (n attempts left)* | Type the installer password again. After 5 wrong attempts the panel locks for 5 minutes. |
| The app says the panel *is not set up by the factory yet (no certificate)* | Contact support with the Panel ID. |
| *Session expired* | Tap **Log in again**. A session ends after 15 minutes without use. |

# 6. Installer only: set the radio channel and add devices

About 2 minutes per device. Wake each device as you add it.

## 6.1 Set the radio channel

1. **Tap the LoRa tab at the bottom, then Set frequency** (on a panel with a channel: **Change channel**).

<img src={require("./img/fig/inst-lora-tab.png").default} width="240" alt="The LoRa tab." />

*Figure @lora-tab: LoRa.* 1 = **Add**. 2 = **Add room**. 3 = the panel's radio channel (*not set* until you set it). 4 = **Set frequency**.

2. **Check the recommended channel and tap Use CH…** The app recommends a free channel; channels other panels nearby use are marked *In use*. If the panel already has devices, the sheet says how many will need to re-join.

<img src={require("./img/fig/inst-channel.png").default} width="240" alt="Choose the radio channel." />

*Figure @channel: Radio channel.* 1 = the recommended channel. 2 = a channel another panel uses. 3 = devices that will need to re-join. 4 = **Use CH…**.

3. **Devices already on the panel re-join.** The app shows **Channel changed to CH…** and lists the panel's devices as they re-join. On each sensor, hold its button for 3 seconds (leak sensor: **SET** on the base; meter: **USR**, cover open); the main water valve finds the new channel by itself within about a minute. Tap **Done**, or **I'll do it later** to keep a reminder on the LoRa tab. On a new panel with no devices yet, just tap **Done**.

<img src={require("./img/fig/inst-channel-changed.png").default} width="240" alt="Channel changed." />

*Figure @channel-changed: Channel changed.* 1 = the new channel and how many devices re-joined. 2 = what to do on the sensors. 3 = the valve re-joins by itself. 4 = **Done**.

<div class="callout-warning">

**Important:** Set the channel before you add devices. Up to 5 panels can share a building, each on its own channel. Changing the channel later means every sensor must re-join (leak sensor: hold **SET**; meter: cover open, hold **USR**; 3 seconds each).

</div>

## 6.2 Add a device

A panel takes up to **12 devices**, of which **4 valves**. Add each device with the device in your hand, its battery in, close to the panel. Fit it in its place afterwards (section 9).

1. **On the LoRa tab, tap Add** (Figure @lora-tab, 1).
2. **Make the device answer** (section 1.1): on a leak sensor hold **SET** on its base for 3 seconds, on a meter open the cover and hold **USR** for 3 seconds; a new valve answers by itself within about a minute, a valve used before needs the **OFF** steps. **Then tap the device under Heard by the panel.** Not listed after a few seconds? Tap **Add device** and type the address.

<img src={require("./img/fig/inst-add-which.png").default} width="240" alt="Which device?" />

*Figure @add-which: Which device?* 1 = a device the panel has heard. 2 = **Add device**.

3. **Check the address, or tap Scan device label** and point the camera at the QR code on the label. Leave the **Device key** as it is, unless the label shows its own key. **Tap Next: kind and name.**

<img src={require("./img/fig/inst-add-address.png").default} width="240" alt="Device address and key." />

*Figure @add-address: The device.* 1 = **Device address**. 2 = **Scan device label**. 3 = **Device key**. 4 = **Next: kind and name**.

4. **Tap the kind, type a short Device name, then tap Next: review.** The kinds are **Leak sensor**, **Water meter**, **Energy meter** and **Main water valve**. Use names the household knows: *Laundry*, *Kitchen sink*.

![What is it?](img/fig/inst-add-kind.png)

*Figure @add-kind: What is it?* 1 = **Leak sensor**. 2 = **Water meter**. 3 = **Energy meter**. 4 = **Main water valve**.

5. **Check the details and tap Add to panel.**

<img src={require("./img/fig/inst-add-review.png").default} width="240" alt="Review and add." />

*Figure @add-review: Review and add.* 1 = address, kind and name. 2 = **Add to panel**.

6. **Make the device answer again:** hold the sensor's button for 3 seconds again (leak sensor **SET**, meter **USR**), or on a valve wait about a minute (a valve used before: repeat the **OFF** steps). You can tap **Continue in the background** and add the next device.

<img src={require("./img/fig/inst-add-waiting.png").default} width="240" alt="Waiting for the device." />

*Figure @add-waiting: Waiting.* 1 = the button to hold. 2 = the app waits for the first message. 3 = **Continue in the background**.

7. **Tap Done** when the app shows **Added to** the panel. Check the battery reading (*Appendix A*), then **close the sensor's cover**.

<img src={require("./img/fig/inst-add-done.png").default} width="240" alt="The device is added." />

*Figure @add-done: Added.* 1 = *Added to* the panel. 2 = the battery voltage. 3 = **Done**.

Repeat steps 1 to 7 for every device.

#### If something goes wrong

| What you see | What to do |
|---|---|
| The device is not under **Heard by the panel** | Check the battery is in and the channel is set (section 6.1). Hold the sensor's button for 3 seconds, close to the panel (leak sensor **SET**, meter **USR**). Or type the address. |
| The device never reports | Hold the sensor's button for 3 seconds again (leak sensor **SET**, meter **USR**). A sensor also reports by itself about every 2 minutes, a valve about every 15 minutes. |
| The device still does not connect (for example, it was on another panel or channel before) | Connect it again, close to the panel. **Leak sensor:** hold **SET** on its base for 3 seconds. **Meter sensor:** open the cover and hold **USR** for 3 seconds. **Main water valve:** first set the valve to OFF (0 %). Then touch and hold its **OFF** button for 1 second and let go. Do this twice. |
| *Panel is full. Remove a device to add another.* | The panel has 12 devices. Remove one first (section 7.3). |
| *N of 4 valves on this panel. Remove a valve to add another.* | The panel has 4 valves. Remove one first. |
| The device is already on another panel | Remove it from that panel first. |

## 6.3 Name the rooms

1. **On the LoRa tab, tap Add room** (Figure @lora-tab, 2) and type a name: *Kitchen*, *Laundry*.
2. **Tap a device and choose its room.** The household sees the room in leak alerts.

## 6.4 Back up or reset the panel

1. **Tap the wrench at the top of the panel's page.** **Manage** opens.

<img src={require("./img/fig/inst-manage.png").default} width="240" alt="Manage." />

*Figure @manage: Manage.* 1 = **Save to file**. 2 = **Open file**. 3 = **Rename** the panel. 4 = **Factory reset…**.

**Save to file** keeps the address, kind and name of every device, for a replacement panel. **Factory reset…** wipes the panel's devices and settings: back up first.

When you are done, log out (door icon, top right) and tap **Close** on the panel.

# 7. Installer only: add a device on the panel

You can add, rename and remove devices on the panel itself, without the app. About 2 minutes per device. Have the device in your hand, with its battery in.

## 7.1 Before you start: the radio channel

The radio channel must be set first, with the Floconnex Installer app (section 6.1). Until then, **Add device** opens this page instead of the steps:

![Ask your installer to set the LoRa frequency.](img/fig/panel-add-frequency.png)

*Figure @add-frequency: The channel is not set yet.* 1 = *Ask your installer to set the LoRa frequency*. 2 = **See setup steps**.

## 7.2 Add a device

1. **On Home, tap Settings (the gear), then System configuration.** Tap the arrow on **Water**. For the energy meter, use **Electrical**.

![System configuration.](img/fig/panel-systemconfig.png)

*Figure @systemconfig: System configuration.* 1 = **Water**. 2 = **Electrical**.

2. **Tap All water devices.**

<img src={require("./img/fig/panel-water-details.png").default} width="320" alt="The Water card." />

*Figure @water-details: Water.* 1 = **All water devices**. 2 = **Leak protection**. 3 = **Close**.

3. **Tap Add device.** The bar shows how many places are left.

<img src={require("./img/fig/panel-water-devices.png").default} width="320" alt="Water devices." />

*Figure @water-devices: Water devices.* 1 = a device with its battery and signal. 2 = **Panel capacity**. 3 = **Add device**.

4. **Tap what you are adding, then Next** (step 1 of 5).

<img src={require("./img/fig/panel-add-kind.png").default} width="320" alt="What are you adding?" />

*Figure @panel-add-kind: What are you adding?* 1 = **Leak sensor**. 2 = **Water meter**. 3 = **Water valve**. 4 = **Next**.

5. **Type the LoRa address from the label, then tap Next** (step 2 of 5). It is under the QR code: 8 characters, 0 to 9 and A to F. The keyboard opens when you tap the field.

<img src={require("./img/fig/panel-add-address.png").default} width="320" alt="The LoRa address." />

*Figure @panel-add-address: LoRa address.* 1 = **LoRa address**. 2 = *8 hex characters, on the label under the QR code.* 3 = **Next**.

6. **Leave Gateway default key selected and tap Next** (step 3 of 5). Choose **Own key** only if the label shows a key of its own (32 characters).

<img src={require("./img/fig/panel-add-key.png").default} width="320" alt="The key." />

*Figure @panel-add-key: Key.* 1 = **Gateway default key** (*Nothing to type*). 2 = **Own key**. 3 = **Next**.

7. **Type a Name, pick the Room and tap Next** (step 4 of 5). The name shows on Home and in alerts, up to 24 characters.

<img src={require("./img/fig/panel-add-name.png").default} width="320" alt="Name and room." />

*Figure @panel-add-name: Name and room.* 1 = **Name**. 2 = **Room**. 3 = **Next**.

8. **Check the details and tap Add device** (step 5 of 5). The card reminds you which button to hold.

<img src={require("./img/fig/panel-add-review.png").default} width="320" alt="Check and add." />

*Figure @panel-add-review: Check and add.* 1 = the button to hold after **Add**. 2 = kind, address, key, name and room. 3 = **Add device**.

9. **Now make the device answer** (section 1.1). The panel shows **Waiting for** the device and counts down 3 minutes. It tells you which button to hold:

<img src={require("./img/fig/panel-add-waiting.png").default} width="320" alt="Waiting for a leak sensor." />

*Figure @panel-add-waiting: Waiting for a leak sensor.* 1 = the panel's hint (turn the sensor over, hold **SET** for 3 seconds), and under it the time left.

<img src={require("./img/fig/panel-add-waiting-valve.png").default} width="320" alt="Waiting for the main water valve." />

*Figure @panel-add-waiting-valve: Waiting for the main water valve.* 1 = the panel's hint: a new valve joins by itself, a valve used before needs the **OFF** steps.

The meters show their own hint: open the cover and hold **USR** for 3 seconds.

10. **Tap Done** when the panel shows that the device **is added** (*Its first message arrived*), then close a meter's cover. **Add another** starts again at step 4.

<img src={require("./img/fig/panel-add-joined.png").default} width="320" alt="The device is added." />

*Figure @panel-add-joined: Added.* 1 = *Laundry leak is added*. 2 = **Add another**. 3 = **Done**.

#### No message after 3 minutes

The panel asks what to do. The device is already saved.

<img src={require("./img/fig/panel-add-timeout.png").default} width="320" alt="No message from the device yet." />

*Figure @add-timeout: No message yet.* 1 = *No message from … yet*. 2 = **Keep waiting**. 3 = **Remove**. 4 = **Keep in list**.

- **Keep waiting:** hold the sensor's button for 3 seconds again (leak sensor **SET**, meter **USR**), then wait.
- **Keep in list:** the device stays in the list and joins when its first message arrives. A sensor reports by itself about every 2 minutes, a valve about every 15 minutes.
- **Remove:** cancels this device.

#### If something goes wrong

| What you see | What to do |
|---|---|
| **The panel could not add it** · *This device address is already in use. Check the label and try again.* | Tap **Try again** and check the address on the label. If the device is on another panel, remove it there first. |
| *A device with this address is already added* | The device is already in the list. |
| *Not a LoRa address of this gateway (xxC0xxxx)* | Check the address on the label. This device does not belong to this kind of panel: contact support. |
| *Only 0-9 and A-F* | The address uses only the digits 0 to 9 and the letters A to F. |
| *Waiting for its first message* in the list | The device was added but has not reported. Check its battery and distance, then hold the sensor's button for 3 seconds again (leak sensor **SET**, meter **USR**). |
| The device still does not connect (for example, it was on another panel or channel before) | Connect it again, close to the panel. **Leak sensor:** hold **SET** on its base for 3 seconds. **Meter sensor:** open the cover and hold **USR** for 3 seconds. **Main water valve:** first set the valve to OFF (0 %). Then touch and hold its **OFF** button for 1 second and let go. Do this twice. |

<img src={require("./img/fig/panel-add-failed.png").default} width="320" alt="The panel could not add it." />

*Figure @add-failed: The panel could not add it.* 1 = why. 2 = **Try again**.

## 7.3 Rename, move or remove a device

1. **Open Settings › System configuration › Water › All water devices** and **tap the device.**
2. **Change the Name or the Room, then tap Save.** The card also shows the LoRa address, the battery, when the panel last heard the device and the signal.

<img src={require("./img/fig/panel-device-edit.png").default} width="320" alt="A device." />

*Figure @device-edit: A device.* 1 = **Name** and **Room**. 2 = address, battery, last heard and signal. 3 = **Remove**. 4 = **Save**.

3. **To remove it, tap Remove, then Remove again.** The device stops reporting to this panel. You can add it again later.

<img src={require("./img/fig/panel-device-remove.png").default} width="320" alt="Remove a device." />

*Figure @device-remove: Remove?* 1 = **Cancel**. 2 = **Remove**.

# 8. Installer only: choose what a leak does

By default a leak raises an alert only: the valve does not close by itself. Ask the household what they want.

1. **Open Settings › System configuration › Water › Leak protection** (Figure @water-details, 2).
2. **Turn on Close valve on leak** if the household wants it. The panel then closes the valves you tick, then alerts. This works without internet.
3. **Tick the valve each sensor closes.** The row **Any new sensor** is used for sensors added later.
4. **Tap Save.**

![Leak protection.](img/fig/panel-leak-protection.png)

*Figure @leak-protection: Leak protection.* 1 = **Close valve on leak**. 2 = the valve each sensor closes. 3 = **Any new sensor**. 4 = **Save**.

The same switch is in the panel's Quick settings and in the Floconnex app.

<div class="callout-info">

**Note:** A valve never reopens by itself. After a leak, someone checks the leak, then opens the valve on the panel or in the Floconnex app.

</div>

# 9. Fit the sensors and the valve

About 20 minutes. Add each device first (section 6 or 7), then fit it where it belongs.

1. **Leak sensors:** place each one **flat on the floor** where water would collect first: under the sink, behind the washing machine, near the hot water system 
2. **Water meter sensor:** clip it onto the water meter so it can count the meter's pulses, then close the meter box lid.
3. **Energy meter sensor:** fit it over the **blinking light (LED)** on the electricity meter. Note the number printed next to the light (often *1000 imp/kWh*).
4. **Main water valve:** a licensed plumber fits it to the main water pipe. A new valve connects by itself within about a minute; a valve used on a panel before needs the **OFF** steps (section 1.1). For a demonstration, stand it near the panel, not connected to a pipe.
5. **Back at the panel, check that each device still reports** in its new place (section 10.1). Each one should show a signal of **Good** or **Fair**. **Weak**: move it closer, or away from metal.

<div class="callout-danger">

**Warning:** Do not open or touch anything inside the electricity meter. The sensor only sits on the outside of the cover.

</div>

# 10. Check that everything works

About 10 minutes. A device can take up to 15 minutes to show its first value.

## 10.1 Check every device and battery

1. **Open Settings › System configuration › Water › All water devices** (Figure @systemconfig to Figure @water-devices). Do the same for **Electrical**.
2. **Check that each device shows a battery and a signal**, and that every battery is **above 20 %**. Fit a new battery in any device at 20 % or less. See *Appendix A*.
3. **On Home, open Water.** The valve shows **Open** and each leak sensor shows **Dry**.

![The Water page.](img/fig/panel-water.png)

*Figure @water: Water.* 1 = water used today. 2 = **Main water valve** and its state. 3 = **Close valve** / **Open valve**. 4 = leak sensors.

## 10.2 Test the valve

The valve must be fitted by a plumber, or standing in demonstration mode.

1. **On the Water page, tap Close valve.** The panel asks to confirm.

<img src={require("./img/fig/panel-valve-confirm.png").default} width="320" alt="Close the main water valve?" />

*Figure @valve-confirm: Confirm.* 1 = **Main water valve**. 2 = **Close valve**. 3 = **Cancel**.

2. **Tap Close valve.** The card shows **Closing…** until the valve answers. The valve answers at its next report, so this can take up to 15 minutes. You can leave the page meanwhile.

![The valve is closing.](img/fig/panel-valve-closing.png)

*Figure @valve-closing: Closing.* 1 = **Closing…**.

3. **When the card shows Closed, tap Open valve** and confirm. The card shows **Open** again.

![The valve is closed.](img/fig/panel-valve-closed.png)

*Figure @valve-closed: Closed.* 1 = **Closed**. 2 = **Open valve**.

If the valve does not answer within 20 minutes, the panel shows **Valve not changed**: check the valve's battery and that it is within range.

## 10.3 Test a leak

Do this with the household, so they know what an alert looks like.

1. **Put a leak sensor in a shallow dish of water.** Within about a minute the panel shows where the leak is, and phones linked to the home get an alert.

![A leak on the panel.](img/fig/panel-leak.png)

*Figure @leak: A leak on the panel.* 1 = where the leak is. 2 = **Close main valve**. 3 = **View water**.

2. **Tap View water** to see which sensor is wet.
3. **Dry the sensor.** The panel says the room *is dry again*. Tap **OK**.

![The leak stopped.](img/fig/panel-leak-stopped.png)

*Figure @leak-stopped: Dry again.* 1 = *Laundry is dry again*. 2 = **OK**. 3 = **View water**.

4. **If the valve closed** (section 8), **open it again:** **Water › Open valve**.

<div class="callout-info">

**Note:** The panel has no speaker. Alerts show on the screen and on the household's phones.

</div>

# 11. Update the panel software

About 10 minutes. Keep the panel plugged in. The panel can also update itself at night (**Automatic updates**).

1. **Open Settings › About this panel** (Figure @settings-top, 3). The top card says **Up to date** or that an update is available.

![Up to date.](img/fig/panel-about-uptodate.png)

*Figure @about-uptodate: Up to date.* 1 = **Up to date** and when the panel last checked. 2 = **Check for updates**. 3 = **Running**: the version on the panel. 4 = **Automatic updates**.

2. **Tap Check for updates.** If there is one, the card shows **Update v… is available** with what is new and the download size.

![An update is available.](img/fig/panel-about-update.png)

*Figure @about-update: An update is available.* 1 = **Update v0.11.0 is available** (the number is the new version). 2 = **Download and install**.

3. **Tap Download and install.** The card shows **Installing v…** and how far it is. The panel then shows **Updating software. Do not unplug.** and the screen turns off.

![Installing.](img/fig/panel-about-installing.png)

*Figure @about-installing: Installing.* 1 = **Installing v…** and the percent done. 2 = **State**: *Installing an update*.

![The update notice.](img/fig/panel-updating.png)

*Figure @updating: Updating software.* 1 = **Updating software. Do not unplug.** 2 = the countdown before the screen turns off.

4. **Wait 3 to 10 minutes.** The screen stays dark while the update installs. This is normal. The panel restarts by itself.
5. **Check the new version.** For about a minute the card says the new version is **on trial**. The panel keeps it by itself when it runs well; **Keep this version** keeps it at once. Then the card shows **Up to date** and **State: Confirmed**.

![The new version is on trial.](img/fig/panel-about-trial.png)

*Figure @about-trial: On trial.* 1 = *v0.10.14 is on trial*. 2 = **Keep this version**. 3 = **Earlier version**. 4 = **Roll back to v…**.

The household sees the same update in the Floconnex app.

#### If something goes wrong

| What you see | What to do |
|---|---|
| **The update to v… failed** · *The download stopped part way: check the network. v0.10.14 is still running.* | Check the Wi-Fi, then tap **Try again**. |
| **Could not check for updates** · *The update server cannot be reached: check the network.* | Check the Wi-Fi, then tap **Try again**. |
| **The update to v… failed** · *The download was damaged.* or *The new version could not be written.* | Tap **Try again**. If it fails again, contact support. |
| The power went off during the update | Nothing is lost. The panel starts on the old version. Update again. |

![The update failed.](img/fig/panel-update-failed.png)

*Figure @update-failed: The update failed.* 1 = what went wrong; the old version is still running. 2 = **Try again**.

## 11.1 Roll back to the earlier version

Use this only if support asks you to.

1. **Open Settings › About this panel and tap Roll back to v…** (the number is the earlier version, shown as **Earlier version**).
2. **Tap Roll back now** in **Roll back to v…?** ("The panel restarts on the earlier version. Your settings stay."). **Cancel** keeps the current version.

![Roll back?](img/fig/panel-about-rollback.png)

*Figure @about-rollback: Roll back?* 1 = the question. 2 = **Cancel**. 3 = **Roll back now**.

# 12. If the panel loses Wi-Fi

The panel keeps protecting the home without Wi-Fi: leak detection, the alert on the panel and the valve all keep working. Only the phones cannot reach the panel meanwhile.

![The panel lost its Wi-Fi.](img/fig/panel-offline.png)

*Figure @offline: No Wi-Fi connection.* 1 = the notice: the panel reconnects by itself.

| What you see | What it means |
|---|---|
| **No Wi-Fi connection** · "The panel lost its Wi-Fi. It reconnects by itself; the app cannot reach it meanwhile." | The router is off or out of range. Check it. |
| **Cannot reach the Floconnex cloud** | The Wi-Fi works but the internet does not. Check the router. |
| **Back online** | Everything works again. |

To check or change the network: **Settings › Wi-Fi** (Figure @settings-bottom, 2).

# 13. Hand over to the household

About 10 minutes, with the household.

1. **Give the household the Floconnex User Guide.** They install the **Floconnex** app and create an account.
2. **Show the link code on the panel.** On Home, tap the bar *Not linked yet · Link to the app*, or open **Settings › Link this panel** (also **Settings › Home › Link to the app**).

![Link to the app, opened from Settings.](img/fig/panel-link-code.png)

*Figure @link-code: Link to the app.* 1 = the 6-digit code. 2 = the QR code. 3 = time left.

3. **The household types the code in the Floconnex app.** The panel shows **Linked**.
4. **Show the leak test** (section 10.3) **and how to open the valve** (section 10.2).
5. **Tell the household** whether the valve closes by itself on a leak (section 8), and what a battery message means.
6. **Log out of the panel** in the Floconnex Installer app.

**Remote support:** there is nothing to set up on site. On panel software 0.10.14 or newer, Floconnex support sets it up from afar. It stays off until the household turns it on in **Settings › Remote support**, and support connects only after they tap **Allow** (User Guide, section 6.4).

# 14. More help

| What you see | What to do |
|---|---|
| The screen stays dark | Check the USB cable at both ends and the power point. |
| Home shows *battery low* | A device is at 20 % or less. Fit a new battery. |
| Home shows **Battery almost empty** | A leak sensor or the valve is at 10 % or less. Replace the battery now. Meters never show this message. |
| The valve stays on **Closing…** | Normal for up to 15 minutes. After 20 minutes the panel shows **Valve not changed**: check the valve has power. |

**Contact your Floconnex contact person.** Give the **Panel ID** (**Settings › Installer access**), what you see, and a photo of the panel.

# Appendix A: Battery levels

Each sensor and the valve reports its battery voltage. The panel shows it as a percent. **Low** is 20 % or less; **critical** is 10 % or less. Home shows **Battery almost empty** only for a leak sensor or the valve.

| Voltage | Meter sensors | Main water valve | Leak sensor |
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

*Last reviewed 2026-12-12.*

# Appendix B: Settings map

![Where each setting is on the wall panel.](img/fig/settings-map-installer.png)

*Figure @settings-map: Settings map.* On **Home**, tap the gear to open **Settings**. The first screen holds the cards on top; swipe up for the rest.

*Last reviewed 2026-12-12.*

# Appendix C: Terms

| Term | Meaning |
|---|---|
| Wall panel | The touch screen on the wall. It runs the home's protection. |
| Floconnex app | The household's phone app. Its own screens call it *Floconnex Home*. |
| Floconnex Installer app | The installer's phone app. |
| Home, household | The place being protected, and the people who share it in the app. |
| Leak sensor | A disc on the floor that detects water. |
| Water meter sensor, energy meter sensor | Sensors on the meters that count water and electricity. |
| Main water valve | The valve that closes the water supply. |
| Panel ID | The panel's unique name, `lcd-` and 12 characters. Give it to support. |
| LoRa, radio channel | The radio the sensors and the valve use to talk to the panel, and the channel (CH1 to CH5) it uses. |
