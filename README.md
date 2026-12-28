# Quansheng UV-K5: Getting Started Guide

A personal field guide to the Quansheng UV-K5 handheld: how to use it, how to flash third-party firmware, how to modify the hardware, and how to use it for:

- ✈️ Listening to **air traffic control** (VHF airband, AM)
- ⚓ Listening to **marine VHF** (two-way maritime radio)
- 🌍 Listening to **shortwave** (with limits, explained below)
- 📻 Getting into **amateur (ham) radio**

> ⚠️ **Status:** The UV-K5 firmware scene changes fast. Version numbers, links and feature lists here were accurate as of late 2026. Before you flash anything, check the project pages linked in [Resources](13-resources.md).

## Download

Each [release](https://github.com/rodneyshupe/quansheng-uv-k5-guide/releases) includes PDF and EPUB versions built from these pages:

- **Full guide:** [PDF](https://github.com/rodneyshupe/quansheng-uv-k5-guide/releases/latest/download/quansheng-uv-k5-guide.pdf) · [EPUB](https://github.com/rodneyshupe/quansheng-uv-k5-guide/releases/latest/download/quansheng-uv-k5-guide.epub)
- **Vancouver channel reference sheet:** [PDF](https://github.com/rodneyshupe/quansheng-uv-k5-guide/releases/latest/download/vancouver-channel-reference.pdf) · [EPUB](https://github.com/rodneyshupe/quansheng-uv-k5-guide/releases/latest/download/vancouver-channel-reference.epub)
- **Vancouver monitoring & scanning guide:** [PDF](https://github.com/rodneyshupe/quansheng-uv-k5-guide/releases/latest/download/vancouver-monitoring.pdf) · [EPUB](https://github.com/rodneyshupe/quansheng-uv-k5-guide/releases/latest/download/vancouver-monitoring.epub)
- **Older versions and release notes:** [all releases](https://github.com/rodneyshupe/quansheng-uv-k5-guide/releases)

## Contents

| # | Guide | What's in it |
|---|-------|--------------|
| 00 | [Quick Start](00-quick-start.md) | UV-K5 V3 from the box to F4HWN Fusion v8, apps, profiles and everyday use |
| 01 | [Hardware Overview](01-hardware-overview.md) | Variants, chips, what the radio can and can't do |
| 02 | [Basic Operation (Stock Firmware)](02-basic-operation.md) | Buttons, VFO vs memory, menus, scanning |
| 03 | [Programming with CHIRP](03-programming-chirp.md) | Cable, drivers, loading channels from a computer |
| 04 | [Custom Firmware](04-custom-firmware.md) | Egzumer, F4HWN and others: how to choose and flash |
| 05 | [Hardware Mods](05-hardware-mods.md) | Antenna, battery, EEPROM, Si4732 shortwave mod |
| 06 | [Airband Listening](06-airband.md) | Setting up AM reception, finding frequencies |
| 07 | [Marine VHF Listening](07-marine-vhf.md) | Marine channels, weather, legality |
| 08 | [Shortwave Listening](08-shortwave.md) | What works, what doesn't, alternatives |
| 09 | [Getting into Ham Radio](09-ham-radio.md) | Licensing, repeaters, first contacts |
| 10 | [Accessories & Antennas](10-accessories-antennas.md) | Shopping list |
| 11 | [Frequency Quick Reference](11-frequency-reference.md) | Cheat sheet |
| 12 | [Troubleshooting](12-troubleshooting.md) | Bricked radio, cable issues, bad reception |
| 13 | [Resources](13-resources.md) | Links, communities, videos |
| 14 | [Multi-Profile Setup](14-multi-profile.md) | F4HWN Fusion configuration banks and scan lists |
| 15 | [F4HWN Fusion Apps](15-apps.md) | How to use each overlay app: spectrum, ship and aircraft decoders, sondes, AirCopy |

**Separate local guide:** [Vancouver Monitoring & Scanning](vancouver-monitoring.md): five ready-made profiles for False Creek, the harbour, BC Ferries and YVR.

## Suggested path

1. **Learn the stock radio first** ([02](02-basic-operation.md)). Tune the NOAA weather band and FM broadcast so you know the controls.
2. **Get a good programming cable** and **back up your calibration data** ([03](03-programming-chirp.md), [04](04-custom-firmware.md)). Do this before anything else.
3. **Listen to airband and marine traffic** on the stock firmware. AM airband works without changes ([06](06-airband.md), [07](07-marine-vhf.md)).
4. **Flash a custom firmware** (F4HWN is the usual choice) for the spectrum display, better scanning and more bands ([04](04-custom-firmware.md)).
5. **Upgrade the antenna.** It's the single biggest improvement you can make ([10](10-accessories-antennas.md)).
6. **Study for your ham licence** while you listen ([09](09-ham-radio.md)).
7. **Hardware mods last**, once you're comfortable ([05](05-hardware-mods.md)).

## Golden rules

- **Receiving is (almost always) fine. Transmitting needs authorization.** You may transmit only on bands you're licensed for, with equipment allowed for that service. The UV-K5 is **not** legal for transmitting on marine, aviation, GMRS/FRS or business bands in the US/Canada.
- **Back up the calibration data before flashing.** Every radio is factory-calibrated. Lose that data and your S-meter, power output and sensitivity will be wrong.
- **"TX unlock" in custom firmware is not permission.** It lets the radio transmit on more frequencies. That doesn't make it legal, and the radio's filtering isn't designed for those bands.

## License

The guide, channel lists and build scripts are public domain ([CC0 1.0](LICENSE)). The F4HWN CHIRP drivers in `chirp/` keep their own GPL licence.
