---
sidebar_position: 4
---

# Floconnex Test: Settings for your home

This page is for testers. It checks **section 10 "Settings for your home"** of the [Floconnex User Guide](./Floconnex%20User%20Guide.md), one part at a time.

## How to read this page

For each part you get:

- **Steps**: what to do on the wall panel or in the app.
- **Expected**: the User Guide figure. The numbers on it match the numbers in the guide.
- **Actual**: a screenshot from a real run (kit v10.19, 21–22 December 2026), where we have one.
- **Verify**: what to look at, and the sums to check the numbers.
- **Result** from that run, and any known issue with the version that fixes it.

Test IDs (E2E-090 to E2E-097) match the Floconnex manual test list.

**Before you start**

- A linked wall panel, and the Floconnex app signed in as the home owner.
- A water meter and an energy meter that already report.
- For 10.6: a way to make the water meter count (one pulse = one tick of the meter).

## Summary of the v10.19 run

| Part | Test | Result | Known issue (fixed in) |
|---|---|---|---|
| 10.1 °C / °F | E2E-090 | Pass | No list on the Temperature row; "70°" without C or F; the app always showed °C (all v10.20) |
| 10.2 Time zone | E2E-091 | Pass | No zone name on the card, e.g. "Sydney (AEDT)" (v10.20) |
| 10.3 Location | E2E-092, 093 | Pass | App place drawn like an input field (v10.20) |
| 10.4 Currency | E2E-094 | Pass. "Money budgets deleted" not proven yet | Two money formats in VND: "₫148 est." and "VND 37" (open) |
| 10.5 Rates | E2E-095 | Pass | Panel showed cents ("100c per kWh"); new rates reached the panel after about 2 min (both v10.20) |
| 10.6 Budget | E2E-096 | Pass | Generic budget push; a removed and re-added meter lost its month's usage (v10.20, in progress) |
| 10.7 Language | E2E-097 | Pass | |

---

## 10.1 Choose °C or °F on the wall panel (E2E-090)

**Steps**

1. Panel: open **Settings**. Under **Display**, tap **Temperature** (callout 1) and choose **°F**.
2. Go back to **Home** and look at the **Weather** tile.
3. Switch back to **°C**.

| Expected (User Guide) | Actual |
|---|---|
| ![Settings with Display and Rates](img/fig/panel-settings-display.png) | ![Temperature set to °F](img/test-ug10/panel-temperature-f.png) ![Weather tile in °F](img/test-ug10/panel-weather-70f.png) |

**Verify**

- The **Temperature** row shows the unit you chose.
- The Weather tile changes at once.
- Check the sum: °F = °C × 1.8 + 32, so 21 °C must read about 70 °F.
- After you switch back, the tile reads about 21° again.
- Optional: restart the panel; the unit must stay.

**Result**: Pass.

**Known issues in v10.19** (all fixed in v10.20)

- The row looks like a drop-down but a tap changes the value with no list. v10.20 opens a list with the current unit ticked.
- The tile shows "70°" with no C or F. v10.20 shows "70°F".
- The app always shows °C. In v10.20 the app follows the panel within a few seconds.

## 10.2 Set the time zone (E2E-091)

**Steps**

1. Panel: **Settings › Time & location**. **Set time automatically** reads *Uses network time*.
2. Tap **Time zone**. Type the first 3 letters of a suburb, for example `Ric`, and tap **Richmond**.

| Expected: Time zone sheet | Expected: after the pick | Expected: new panel |
|---|---|---|
| ![Time zone sheet](img/fig/panel-place-quick-picks.png) | ![After you pick a suburb](img/fig/panel-place-after-pick.png) | ![Time zone, first-run setup](img/fig/panel-setup-zone.png) |

**Verify**

- The sheet has **Search suburb**, the main cities, and the current city ticked.
- After the pick:
  - the clock moves to the new zone;
  - the Weather tile names the new place;
  - **Home › Address** shows the suburb.
- In the app, **Settings › Home location** shows the same place within a few seconds.

**Result**: Pass.

**Known issue in v10.19**: the card shows no zone name. v10.20 shows it, for example "Sydney (AEDT)", and the row opens a sheet with the zone and its UTC offset.

## 10.3 Set your home's location (E2E-092, E2E-093)

**Steps**

1. Panel: **Settings › Home › Address**. Type `zzzz`.
2. Clear the field, type your suburb (for example `Manly`) and pick it.
3. Open the **Weather** page.
4. App: **Settings › Home location**.

| Expected: Location sheet | Expected: results | Expected: no suburb found | Expected: no internet |
|---|---|---|---|
| ![Location sheet](img/fig/panel-place-address.png) | ![Results](img/fig/panel-place-results.png) | ![No suburb found](img/fig/panel-place-no-hits.png) | ![No internet](img/fig/panel-place-offline.png) |

| Expected: Weather page | Expected: app | Actual: app |
|---|---|---|
| ![Weather page](img/fig/panel-place-weather.png) | ![Home location](img/fig/app-home-location.png) | ![Home location, Manly](img/test-ug10/app-home-location.png) |

**Verify**

- Step 1 shows **No suburb found. Check the spelling.**
- Step 2: **Home › Address** shows the new suburb.
- Step 3: the Weather page names the new place.
- Step 4:
  - the app shows the same place with **Set on your wall panel**;
  - you cannot edit it in the app.
- Optional "no internet" check: unplug the router's internet and search again. You see the message and the main cities.

**Result**: Pass. The "no internet" case was not run.

**Known issue in v10.19**: the app draws the read-only place like an input field and does not say how to change it. v10.20 shows an info card with the time zone and a line on how to change the place.

## 10.4 Choose your currency (E2E-094)

**Steps**

1. App: **Settings › Rates & billing › Currency**. Type `xyz`, then clear it.
2. Tap another currency, for example **Vietnamese dong**. Read the dialog and tap **Change to VND**.
3. Look at the panel **Home** and **Water** screens.
4. Change back to your own currency and enter your rates again (10.5).

| Expected: currency list | Expected: confirm |
|---|---|
| ![Home currency](img/fig/app-currency-sheet.png) | ![Change currency](img/fig/app-currency-confirm.png) |

| Actual: panel Home in VND | Actual: panel Water in VND |
|---|---|
| ![Home in VND](img/test-ug10/panel-home-vnd.png) | ![Water in VND](img/test-ug10/panel-water-vnd.png) |

**Verify**

- Step 1:
  - a search box;
  - **Suggested for your home** with your currency ticked;
  - all currencies listed;
  - **No currency found** for `xyz`.
- Step 2:
  - the dialog warns that rates and money budgets are **not converted**;
  - after the change, **Rates & billing** shows default rates in the new currency.
- Step 3: amounts use the new currency.
  - Currencies with no cents (VND) show whole numbers.
  - Check the sums with the default VND rates (7,400 VND per kL and 2,159.9 VND per kWh):
    - 5 L × 7.4 = **VND 37**;
    - 0.751 kWh × 2,159.9 = **VND 1,622**.
- Step 4: back in dollars, amounts have two decimals (for example A$0.20).
- Money budgets: set a budget **in money** (10.6), change the currency, and check that the budget is gone.

**Result**: Pass. "Money budgets are deleted" is **not proven yet**: there was no money budget when the currency changed.

**Known issue (open)**: the Water ring shows "₫148 est." while Home and Costs show "VND 37". The panel uses two money formats.

![Water ring with ₫](img/test-ug10/panel-water-ring-vnd.png)

## 10.5 Enter your electricity and water rates (E2E-095)

**Steps**

1. App: **Settings › Rates & billing**. Before you change anything, the rates read *Default estimate*.
2. Set the electricity **Usage rate** (Flat rate) to **1** A$/kWh and the water **Usage rate** to **10** A$/kL. **Save** each.
3. Panel: **Settings › Rates**. Tap a rate.
4. Change electricity to **2**, then back to **1**.

| Expected (User Guide) | Actual: before you set rates | Actual: panel Home after |
|---|---|---|
| ![Rates & billing](img/fig/app-rates.png) | ![Default rates](img/test-ug10/app-rates-default.png) | ![Home tiles in A$](img/test-ug10/panel-home-tiles-aud.png) |

**Verify**

- The panel **Settings › Rates** shows the same values. Tapping one says the rates are changed in the Floconnex app.
- Check the sums:
  - 75 L × A$10 per kL = **A$0.75**;
  - 0.09 kWh × A$1 = **A$0.09**.
- Step 4: the app's costs change at once. All past usage is priced at the current rate.

**Result**: Pass.

**Known issues in v10.19** (both fixed in v10.20)

- The panel showed electricity in cents ("100c per kWh") and water in dollars. v10.20 shows "A$1.00 per kWh".
- A new rate reached the panel after up to about 2 minutes. In v10.20 it arrives within seconds. Re-check: save a rate and time it on the panel (it should take under 5 s).

## 10.6 Set a monthly budget (E2E-096)

**Steps**

1. App: **Settings › Monthly budget**. With no budget, it shows *No budget yet*, the 80 % / 100 % line, **Set a water budget** and **Set an electricity budget**.
2. Set a water budget in **Units**, for example **200 L**.
3. Change it to just above this month's use (for example **24 L** when the month is at 20 L).
4. Make the meter count once, so the month goes over the budget.
5. When you finish, **Remove** the budget, or later tests keep raising budget alerts.

**Verify**

- Step 2: the card reads, for example, *20 L of 200 L, 10 %*, with *At this pace …*.
- Step 3: saving the budget raises the **80 %** alert at once. The phone gets a push and the card shows an *80 % used* chip.
- Step 4: within about 15 minutes the **100 %** alert arrives on the phone.
- Every member of the home sees the same progress.

**Result**: Pass. The 100 % alert came 9 minutes after the pulse.

**Known issues in v10.19** (fix in progress for v10.20)

- The push is generic ("check this month's water use against your budget"). v10.20 names the level and the amounts, for example *25 L of 24 L*. Reaching 100 % no longer sends an extra "cleared" push for 80 %.
- A meter that is removed and added again loses its usage for the month. *At this pace* is then projected from one day.

## 10.7 Language (E2E-097)

**Steps**

1. Look for a language option in the panel **Settings** and the app **Settings**.

**Verify**

- There is no language option. The panel and the app are in English only, as the User Guide says.

| Actual: app Settings, top | Actual: app Settings, bottom |
|---|---|
| ![App Settings, top](img/test-ug10/app-settings-top.png) | ![App Settings, bottom](img/test-ug10/app-settings-bottom.png) |

**Result**: Pass. Neither the app nor the panel has a language option.

---

## Screenshots still to take

| Part | Screen |
|---|---|
| 10.2 | Panel time zone sheet, and the card after the pick (v10.20: "Sydney (AEDT)") |
| 10.4 | App currency list and confirm dialog; panel after switching back |
| 10.5 | Panel **Settings › Rates** (v10.20: "A$1.00 per kWh") |
| 10.6 | App budget card at 10 %, 80 % and 100 %; the push on the phone |
| 10.7 | Panel Settings with no language option |

Blur names, Panel IDs and addresses before you add a screenshot here.
