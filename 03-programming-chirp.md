# 03 · Programming with CHIRP

CHIRP is free, open-source radio programming software. It's the easiest way to load dozens of channels (airband, marine, repeaters) into the UV-K5.

## 1. The programming cable

The UV-K5 uses a **Kenwood 2-pin (K-plug) USB programming cable**. The same cable flashes firmware.

| Chipset | Verdict |
|---------|---------|
| **CH340 / CH341** | ✅ Works well on macOS/Windows/Linux |
| **FTDI** (genuine) | ✅ Works well |
| **CP2102** | ✅ Works well |
| **Prolific PL2303** (clones) | ⚠️ Avoid. Counterfeit chips are blocked by Windows drivers and are unreliable on macOS. |

Many UV-K5 bundles include a cable. Quansheng-branded cables are usually CH340.

**Getting the plug to seat:** the K-plug must be pushed in *firmly*, all the way. A cable that's only part-way in is the #1 cause of "radio not responding" errors.

### macOS notes

- Modern macOS has a built-in CH34x driver. Plug in the cable and check that it appears:
  ```bash
  ls /dev/cu.*
  # look for something like /dev/cu.usbserial-XXXX or /dev/cu.wchusbserialXXXX
  ```
- If nothing appears, install the WCH CH34x driver from the chip maker (wch-ic.com) and approve it in **System Settings → Privacy & Security**.

## 2. Install CHIRP

- Download **CHIRP-next** (the current builds) from <https://chirpmyradio.com>.
- macOS: the `.app` build works. If Gatekeeper blocks it, right-click → **Open**.
- Update often. UV-K5 support is under active development.

## 3. First download = your backup

1. Turn the radio **on** normally (not in flash mode), with the volume up a bit.
2. CHIRP → **Radio → Download From Radio**.
3. Vendor **Quansheng**, Model **UV-K5** (or the driver that matches your firmware; see below), and pick your serial port.
4. **Save the image right away** (`File → Save As…` → e.g. `uv-k5-original-YYYYMMDD.img`). Keep it somewhere safe; it includes your settings.

> The UV-K5 CHIRP image usually holds the whole 8 KB EEPROM, calibration included. Still, make a **separate dedicated calibration backup** with the tools in [04](04-custom-firmware.md#step-1-back-up-calibration) and keep both. Firmware changes can move things around.

## 4. Drivers for custom firmware

The stock CHIRP UV-K5 driver expects stock-like memory layouts. Custom firmwares change that layout:

| Firmware | CHIRP driver |
|----------|--------------|
| Stock | Built-in **Quansheng UV-K5** |
| Egzumer | Built-in **UV-K5 (egzumer)** in recent CHIRP builds, or load the `.py` module from the project's repo |
| F4HWN | Load the F4HWN driver module from the F4HWN repo (`File → Load Module`) |
| Others | Check the firmware's README |

> **Always re-download from the radio after flashing new firmware** before you upload anything. Don't upload an image made with a different driver.

## 5. Importing channel lists

CHIRP can import from:

- **RepeaterBook** (`Radio → Query Data Source → RepeaterBook`): local ham repeaters by location.
- **CSV files**: use this for airband and marine lists. A CSV skeleton is in [11 · Frequency Quick Reference](11-frequency-reference.md#chirp-csv-templates).
- **Other CHIRP images**: copy/paste rows between open tabs.

### Channel fields that matter

| Field | Airband | Marine | Ham repeater |
|-------|---------|--------|--------------|
| Frequency | e.g. 119.100 | e.g. 156.800 | e.g. 146.940 |
| Duplex / Offset | (none) | (none) for listening | `-` / 0.600 |
| Tone mode | (none) | (none) | `Tone`, with rToneFreq set (e.g. 100.0) |
| Mode | **AM** | **FM** (wide) | **FM** or **NFM** |
| Power | Low | Low | Low/Mid/High |
| Skip / Scan list | Your choice | Your choice | Your choice |

## 6. Uploading

1. Edit the channels in CHIRP.
2. **Radio → Upload To Radio**.
3. The radio restarts when the upload finishes. Check a few channels.

## Tips

- Set up **channel groups by number**: e.g. 1–30 ham, 31–60 airband, 61–90 marine, 91–99 weather. Scan lists make it easy to scan just one group.
- **Channel names are short** (about 10 characters). Use abbreviations: `YVR TWR`, `CH16 DIST`, `WX1`.
- Keep the master channel list in a CSV in this repo so you can rebuild after a firmware change.
