#!/usr/bin/env bash
# sim-neutral-data.sh FIRMWARE_DIR: make the firmware simulator's sample data neutral before the guide shots
# (sim_shots.py). Local edits only, never committed to the firmware repo: every Panel ID becomes
# lcd-a0b1c2d3e4f5, the sample owner "Sample User", the sample device addresses A1C0B2D3 (listed) and B4C0D5E6 (added; a panel accepts only xxC0xxxx), the valves
# "Main water valve", the meter "Water meter". Also adds SettingsHardware.cpp to sim.cmake if missing (fixed on firmware main by #521; needed only for an older checkout
# between #519 and #521, where the simulator did not link). Re-run safe.
set -euo pipefail
F=${1:?firmware dir (…/allianz-dashboard-lcd-firmware/firmware)}
S=$F/vendor/nube/allianz/product/sim/src
sed -i -E 's/"lcd-[0-9a-f]{12}"/"lcd-a0b1c2d3e4f5"/g' "$S"/*.cpp
sed -i -E 's/applyOwner\("[A-Z][a-z]+"\)/applyOwner("Sample User")/; s/applyOwner\(linked \? "[A-Z][a-z]+"/applyOwner(linked ? "Sample User"/' "$S/ActiveProductSim.cpp"
sed -i -E 's/snprintf\(v\.owner, sizeof v\.owner, "%s", "[^"]+"\)/snprintf(v.owner, sizeof v.owner, "%s", "Sample User")/' "$S/ActiveProductSim.cpp"
sed -i -E 's/\{(0x[0-9A-F]{8}u), "[^"]+", "Kitchen", 100\.0f, true\}\};/{\1, "Main water valve", "Kitchen", 100.0f, true}};/' "$S/ActiveProductSim.cpp"
sed -i -E 's/"Sim water meter"/"Water meter"/g; s/"MainValve"/"Main water valve"/g' "$S/ActiveProductSim.cpp"
# the listed sample devices: A1C0B2D3 (+ row); the device the add flow adds: B4C0D5E6 (a new address)
sed -i -E 's/setAddress\("[0-9A-F]{8}"\)/setAddress("B4C0D5E6")/; s/(kFirst = )0x[0-9A-F]{8}u/\10xA1C0B2D3u/; s/(d\.id = )0x[0-9A-F]{8}u;/\10xA1C0B2D3u;/' "$S/ActiveProductSim.cpp"
sed -i -E 's/(kSampleAddress = )0x[0-9A-F]{8}u/\10xA1C0B2D3u/' "$S/SimDeviceService.cpp"
# the water meter of the "Meter pulses" row (named constant since panel 0.10.25): the address its device sheet shows
sed -i -E 's/(kWaterMeterAddress = )0x[0-9A-F]{8}u/\10xA1C0B2D5u/' "$S/SimDeviceService.cpp"
# ... with the value a new meter is stored with since panel 0.10.25 (0.5 L/pulse), as the figure's caption says, not "not set"
sed -i -E '/struct SimWaterPulses/,/bool read/s/std::int32_t value = 0;/std::int32_t value = u::meter_pulse::specOf(u::PulseKind::Water).start;/' "$S/ActiveProductSim.cpp"
sed -i -E 's/\{"Main", "Kitchen", "Garden"/{"Main water valve", "Kitchen", "Garden"/; s/\{"Main valve", "Water valve"/{"Main water valve", "Water valve"/' "$S/SimDeviceService.cpp"
# the name the add flow types: ALZ_SIM_ADD_NAME (the meter and valve shots), else the sample "Laundry leak"
grep -q ALZ_SIM_ADD_NAME "$S/ActiveProductSim.cpp" || sed -i 's/f\.setName("Laundry leak"); f\.setRoom(3);/f.setName(std::getenv("ALZ_SIM_ADD_NAME") != nullptr ? std::getenv("ALZ_SIM_ADD_NAME") : "Laundry leak"); f.setRoom(3);/' "$S/ActiveProductSim.cpp"
# sample valves: the first one is the "Main water valve" (not in simBadges, panel 0.10.33: it does not know the number of devices)
sed -i '/static void simBadges/,/^}/!s/std::snprintf(d\.name, sizeof d\.name, "Valve %d", i + 1);/std::snprintf(d.name, sizeof d.name, i == n - valveCount() ? "Main water valve" : "Valve %d", i + 1);/' "$S/SimDeviceService.cpp"
# sim bug: snprintf(d.name, ..., nameOr(d.name)) copies a buffer onto itself and empties the first sample's name
# ("Remove ?", a blank row in Leak protection): copy only when ALZ_SIM_DEVICE_NAME is set
sed -i 's/if (i == 0) std::snprintf(d\.name, sizeof d\.name, "%s", nameOr(d\.name));/if (i == 0 \&\& std::getenv("ALZ_SIM_DEVICE_NAME") != nullptr) std::snprintf(d.name, sizeof d.name, "%s", nameOr(d.name));/' "$S/SimDeviceService.cpp"
# the "bench" Wi-Fi scan (the keyboard shot) lists a real site's networks: rename them by position, and the
# configured network, to sample names
perl -0pi -e 'my @n = ("Home-WiFi", "Family_Home-5G", "Cafe Guest", "Neighbour-2G", "Office-Printer", "Upstairs", "Garage", "Guest-5G"); my $i = 0;
  s{(strncmp\(gState, "bench", 5\) == 0\) \{)(.*?)(\} else if \(!empty\))}{ my ($a, $b, $c) = ($1, $2, $3);
    $b =~ s/add\(f, "[^"]*"/"add(f, \"" . $n[$i++ % 8] . "\""/ge; $b =~ s/snprintf\(f\.ssid, sizeof f\.ssid, "[^"]*"\)/snprintf(f.ssid, sizeof f.ssid, "Home-WiFi")/; $a . $b . $c }se' "$S/ActiveProductSim.cpp"
C=$F/vendor/nube/allianz/product/sim.cmake
grep -q SettingsHardware.cpp "$C" || sed -i 's|"${_alz}/specs/allianz_ui_pro/src/SystemSlots.cpp" |&"${_alz}/specs/allianz_ui_pro/src/SettingsHardware.cpp" |' "$C"
echo "neutral sample data applied in $F"
