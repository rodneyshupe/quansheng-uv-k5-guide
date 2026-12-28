# 04 · Custom Firmware

The UV-K5's stock firmware was reverse-engineered and released as open source. Since then, the community has built firmwares that add a **spectrum analyzer**, **better AM reception**, **SSB demodulation**, **wider frequency coverage**, a **dBm S-meter** and much more.

Flashing is **reversible**: the bootloader is in a protected area, so you can almost always flash another firmware (or stock) back on.

---

## Firmware family tree (simplified)

```
Quansheng stock firmware
   └─ DualTachyon: open-source re-implementation (the foundation)
        └─ OneOfEleven (1o11): large feature mod
        └─ fagci: spectrum analyzer and receiver-focused builds
        └─ Egzumer: merged 1o11 + fagci + fixes ("uv-k5-firmware-custom")
              └─ F4HWN (Armel): Egzumer fork, actively developed, the usual pick today
        └─ IJV, losehu and others: alternative feature sets (losehu supports the Si4732 HF mod)
```

## Which one should I pick?

| Firmware | Best for | Notes |
|----------|----------|-------|
| **F4HWN** (armel/uv-k5-firmware-custom) | **Most people. Start here.** | Actively maintained. Several editions (e.g. *Bandscope*, *Broadcast*, *Basic*, *RescueOps*) because everything won't fit in 64 KB. Its own CHIRP driver. |
| **F4HWN for V3 / UV-K1** (armel/uv-k1-k5v3-firmware-custom) | **UV-K5 V3 and UV-K1 owners** | The F4HWN port for the newer PY32F071 radios. From v8.0.0 there's one edition, **Fusion** (the Service edition was dropped). The extra flash adds Multiboot (several firmwares), [Multiconfig](14-multi-profile.md) (five setups), and add-on apps. Managed with **UV Studio**. |
| **Egzumer** (egzumer/uv-k5-firmware-custom) | Stable classic | The project F4HWN grew from. Less active now, but very well documented. |
| **fagci** builds (e.g. *s0v4*, *r3b0rn*) | **Receive-only explorers** | Spectrum and scanning focused. Some builds **disable TX completely**. |
| **losehu** | **Si4732 HF mod** owners | Needs the **EEPROM upgrade**. Interface partly Chinese-first; check the docs. |
| **IJV** | Feature-hungry tinkerers | Big feature set; some builds need an EEPROM upgrade. |
| **Stock** | Going back | Keep a copy of the stock `.bin` for your hardware version. |

### Features that matter for your goals

| Goal | Feature to look for |
|------|---------------------|
| Airband | **AM fix** (much better AM AGC, less distortion on strong signals), 8.33 kHz step |
| Marine | Easy scan lists, dual watch on Ch16 |
| Shortwave | Extended low range (down to ~18 MHz or lower), **USB/LSB** demod. Results are limited without the Si4732 mod. |
| Ham | dBm S-meter, DTMF, roger beep, tone scan, better repeater handling |
| Exploring | **Spectrum analyzer / bandscope** (usually **F + 5**) |

---

## Step 0: identify your hardware

**Do not skip this.** Newer production runs (e.g. some **UV-K5 V3**, **UV-K1** family) use a **different MCU** and need firmware built for them. Flashing a DP32G030 build onto one won't work.

How to tell:
1. Look at the **box/label/model sticker** and where and when it was bought.
2. Put the radio in bootloader mode (below) and connect a web flasher. It reports the **bootloader version** (e.g. `2.00.06` on classic UV-K5s). Compare that with the firmware README.
3. Check the firmware project's README and issue tracker for your exact model name.
4. Already running F4HWN? **MENU → SysInf** names the firmware. On a V3 the first page shows the version and edition (for example v8.0.0, Fusion) and the running **SLOT** and **CFG** bank.

The model sticker isn't reliable: see the example in [01](01-hardware-overview.md#model-variants-check-yours-before-flashing).

---

## Step 1: back up calibration

The last 512 bytes of the EEPROM (**0x1E00–0x1FFF**) hold **factory calibration** (RSSI, TX power, squelch thresholds, battery). It's unique to your radio.

Back it up with **at least one** of these, ideally two:

- **Web tool:** the Egzumer/F4HWN web "uvtools" pages have **calibration/EEPROM dump** functions (Chrome/Edge).
- **CHIRP:** download from the radio and save the image ([03](03-programming-chirp.md)).
- **k5prog** (command line, by SQ5BPF): reads/writes the EEPROM over the serial cable.
- **UV-K5 V3 / UV-K1:** use **[UV Studio](https://armel.github.io/uvstudio/)** (Chrome/Edge). It saves a `calibration.dat` file, and can also make a **full external flash backup** that includes every Multiconfig bank and Multiboot slot.

Save the backup in **this repo** (e.g. `backups/calibration-YYYYMMDD.bin`) **and** somewhere else (cloud/USB).

> If calibration is ever lost, a generic calibration from another radio "works" but won't be accurate for yours.

---

## Step 2: get the firmware file

- Download the **`.bin`** (packed/encrypted format for the official bootloader) from the project's **GitHub Releases** page.
- Pick the edition that matches your needs and **your hardware**.
- Ignore random `.bin` files from forums or video descriptions. Get them from the project's releases.

---

## Step 3: enter bootloader (flash) mode

1. **Turn the radio off.**
2. **Hold PTT**, then turn the radio **on** with the volume knob.
3. The **screen stays blank** and the **flashlight LED turns on** (it may flash). This is bootloader mode.
4. Release PTT.
5. Plug in the programming cable firmly.

---

## Step 4: flash

### Option A: web flasher (easiest; works on macOS)

1. Open the flasher linked from the firmware's README (e.g. Egzumer's **uvtools** at `egzumer.github.io/uvtools`, or F4HWN's own tool) in **Chrome or Edge**. Safari and Firefox don't support Web Serial.
2. Choose **Flash firmware**, select the `.bin`, click **Flash**, and pick the serial port (`cu.usbserial…` / `cu.wchusbserial…`).
3. Wait for 100%. The radio restarts with the new firmware.

### Option B: command line

- **k5prog** (SQ5BPF) and Python tools such as **k5tool** / **uvk5-flasher** can flash from a terminal. Handy for scripting or when Web Serial gives you trouble.

### Option C: Quansheng's official Windows updater

- Works for stock and most packed custom builds. Windows only.

---

## Step 5: after flashing

1. **Factory reset settings** if the firmware README says so (often needed when changing between firmware families).
2. **Re-download in CHIRP with the matching driver** before uploading channels.
3. Check that calibration is intact: S-meter readings and TX power should look sane. Restore from your backup if not.
4. **Show channel names.** Set **ChDisp** (channel display mode) to **NAME + FREQ** so memories show names like `CH16` or `YHC TWR` with the frequency underneath. Set it on the radio (**MENU → ChDisp**) or in CHIRP under **Settings → Channel Display Mode (ChDisp)**, then upload. The options are FREQ, CH NUM, NAME and NAME + FREQ. Names only appear in memory mode, not VFO mode.
5. Read the firmware's **key map**. Custom firmwares rebind keys (e.g. **F + 5** = spectrum, long-press keys for mode changes).

### Upgrading F4HWN Fusion from v7 to v8 (V3 / UV-K1)

The [v8.0.0 release notes](https://github.com/armel/uv-k1-k5v3-firmware-custom/releases/tag/v8.0.0) give these steps:

1. **Back up first:** save your channels with CHIRP and the **v7** driver (each Multiconfig bank you use), and back up calibration in UV Studio.
2. In the current **UV Studio**, flash `f4hwn.fusion.v8.0.0.bin`. It's the only v8 firmware file; there's no Service edition.
3. **Keep the cable connected.** Let UV Studio restart the radio, then write and verify the matching firmware assets.
4. In UV Studio's **App Manager**, choose the **v8.0.0 catalog** and reinstall your apps. v7 apps don't run on v8 ([Add-on apps](#add-on-apps-v3--uv-k1-f4hwn-fusion)), and the spectrum analyzer is now the **Spectrum** app.
5. In CHIRP, load the v8 driver, `f4hwn.chirp.k1-k5v3.v8.0.0.py` (it comes with the release), and **download a fresh image** before you edit or restore channels.

A reset isn't normally needed coming from the official v7.0.0. **Don't upload an image saved under v7** to a radio running v8; the release notes warn never to upload a settings image made for another firmware version. Paste your channels into a fresh v8 download instead.

Other v8 changes worth knowing:

- The RX/TX log is now the **RF Log** app, and logging is off until you turn on the **RfLog** menu setting.
- New Radio menu items: **MyCall** (your callsign; the welcome-message lines are no longer used for it) and **AprsRx**, **AprsAk**, **AprsBn** for APRS. **AprsAk** and **AprsBn** make the radio transmit on its own, so leave them off unless you're licensed.

---

## Using the spectrum analyzer (most custom firmwares)

- Usually **F + 5**. The frequency you're on becomes the centre of the sweep.
- Active frequencies show up as spikes. It's great for finding busy airband or marine frequencies fast.
- Key layouts differ between firmwares. The keys below are for F4HWN; for others, check the firmware's README.

### F4HWN spectrum keys

On **V3 / UV-K1 (F4HWN Fusion)** the spectrum is an add-on app named **Spectrum**. Install it from UV Studio first ([Add-on apps](#add-on-apps-v3--uv-k1-f4hwn-fusion)); then **F + 5** opens it, as does the app launcher (**F + 7**). On the original UV-K5 it's built in.

**Sweep screen:**

| Key | Does |
|-----|------|
| **1** / **7** | Wider / narrower step between bars (how much of the band the graph covers) |
| **2** / **8** | Bigger / smaller step for **▲ / ▼** |
| **▲ / ▼** | Move the sweep up / down the band. On Fusion, during a received signal this stops listening and resumes sweeping that way |
| **3** / **9** | Raise / lower the top of the graph (max dB). On Fusion in AUTO mode, cycles the sensitivity WEAK / NORM / STRG instead |
| **4** | Change the number of bars |
| **5** | Type the bottom frequency of the sweep, in MHz (**\*** is the decimal point) |
| **6** | Change receive bandwidth |
| **0** | Change modulation: FM / AM / USB |
| **\*** / **F** | Raise / lower the squelch trigger level (on Fusion, 1 dB steps, MANUAL mode only) |
| **MENU** (Fusion only) | Short press: switch AUTO / MANUAL trigger. Long press: reset the spectrum to defaults |
| Side key 1 | Leave the current frequency out of the sweep (blacklist) |
| Side key 2 | Backlight on/off |
| **PTT** | Open the detail monitor for the signal you've just heard. It **doesn't transmit** |
| **EXIT** | Leave the spectrum. Fusion saves your spectrum settings when you exit |

On a UV-K1, **◀ / ▶** take the place of **▲ / ▼** (the **SetNav** setting).

**Detail monitor** (after **PTT**): **MENU** steps through the receiver gain settings and **▲ / ▼** adjust them; on Fusion, side key 1 holds the squelch open. **EXIT** goes back to the sweep.

Source: the F4HWN wiki's spectrum pages for the [UV-K5](https://github.com/armel/uv-k5-firmware-custom/wiki/Spectrum-analyzer) and [V3 / UV-K1](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Spectrum-analyzer).

---

## Add-on apps (V3 / UV-K1, F4HWN Fusion)

On V3 hardware, F4HWN Fusion can run small **overlay apps** from the radio's extra flash. Version 8.0.0 has 51 official apps. F4HWN calls all of them experimental. How to use each one is in [15 · F4HWN Fusion Apps](15-apps.md).

- **Install:** in [UV Studio](https://armel.github.io/uvstudio/), open **Apps → Catalog** and choose **Install** on an app, or install all the official apps at once. You can also install a local `.app` file. A **Community** tab has apps F4HWN hasn't reviewed.
- **Launch:** **F + 7** opens the launcher. Pick an app with **▲ / ▼** (or type its number) and press **MENU**. **EXIT** goes back to the launcher.
- **Space:** the apps share 768 KiB of external flash. All 51 official apps fit together (648 KiB).
- **Match the firmware version.** Apps built for v7 don't run on v8.0.0. After you flash v8.0.0, reinstall every app from the v8.0.0 catalog, and keep each `.app` file with the firmware release it came from. Reinstalling can reset an app's settings and history, especially APRS and Sonde. A mismatched app shows `UPDATE APP`, `UPDATE FIRMWARE`, `REINSTALL APP` or `NOT SUPPORTED`.

### Receive and decode

| App | Does |
|-----|------|
| **Spectrum** | The spectrum analyzer. Install it for **F + 5** to work ([keys](#f4hwn-spectrum-keys)) |
| **Spectrum3D** | Scrolling 3D view of the spectrum |
| **AIS RX** | Decodes ship-tracking data on marine Ch 87B/88B (161.975 / 162.025 MHz), the same data MarineTraffic shows. See [07](07-marine-vhf.md) |
| **DSC RX** | Marine digital selective calling on Ch 70. Bench-tested; not yet confirmed on live traffic |
| **ATIS RX** | Station identities on European inland waterways (not airport ATIS) |
| **ACARS RX** | Short text messages that aircraft send on airband. Keeps about 30–200 messages, even after power-off. See [06](06-airband.md) |
| **POCSAG RX** | Pager messages, 512 and 1200 baud |
| **EPIRB 406** / **Scan 406** | Decodes 406 MHz distress-beacon bursts / scans the 406 MHz beacon channels and hands bursts to EPIRB 406 |
| **Sonde** | Weather-balloon radiosonde decoder (M10, M20, MRZ, RS41, or Auto). The single-type apps **Sonde M10**, **M20**, **MRZ** and **RS41** are also in the catalog; Sonde replaces them |
| **CW Decode** | Decodes Morse code |
| **Broadcast FM** | FM broadcast receiver with memories and station scan |
| **AF Scope** / **AF Spectro** | Oscilloscope / audio spectrum and sonogram of the received audio. **MENU** switches between them |
| **Fox Hunt** / **Sig Finder** | Signal-strength and direction-finding aids. Sig Finder also detects distress homers |
| **GeoNav** / **QR Map** | Bearing and distance to a position from Sonde or APRS / that position as a map QR code |
| **RF Log** | Browses the receive and transmit log (newest 512). Turn on the **RfLog** menu setting first |

### Apps that transmit

These need a licence that covers the frequency and mode: for most of them, an amateur licence ([09](09-ham-radio.md)).

| App | Does |
|-----|------|
| **APRS** | APRS receive, position beacons, messages and digipeater. Background receive (the **AprsRx** setting) is off by default |
| **KISS TNC** | Makes the radio a packet modem over USB-C for APRSdroid or another KISS app |
| **CW Keyer** / **CW Mem** / **CW USB** | Sends Morse with the PTT or side keys / from nine stored messages / from a USB-C straight key or paddle |
| **Beacon** | Morse beacon, fox-hunt style |
| **SSTV** | Sends the boot logo as a picture, and receives black-and-white SSTV in 14 modes |
| **ToneCall** | Selective-calling tone sequences (ZVEI or CCIR) |
| **Beam** / **AirCopy** | Copy one channel / channels and settings to another radio over the air. AirCopy uses 434.500 MHz at the lowest power, and both radios need the same firmware build and AirCopy version |
| **PMR446** | The 16 channels of Europe's licence-free 446 MHz walkie-talkie service. **Don't transmit on it in North America**: 446 MHz is a ham band here. F4HWN also says the intended use is receive only |

### Utilities, games and demos

- **Utilities:** **ChannelBook** (browse the active bank by scan list, name or memory range), **CW Mem Edit** (edit the CW Mem messages and your callsign), **CW Trainer** (Morse practice, no transmitting), **Flash Map** (what's stored in the external flash), **SystemInfo** (firmware, hardware, battery and memory) and **Resistor** (colour-code calculator).
- **Games:** Breakout, Hell Maze, Minesweeper, Rapid Roll, Snake, Sokoban, Space Impact and Tetris.
- **Demos:** Cube3D, Plasma and **Bad Apple**, a 3-minute animated video. At 46 pages (184 KiB) it's by far the largest app, so skip it if you're short of space.

Sources: the [v8.0.0 release notes](https://github.com/armel/uv-k1-k5v3-firmware-custom/releases/tag/v8.0.0) and the F4HWN wiki's [Overlay applications](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Overlay-applications) and [Overlay apps](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Overlay-apps) pages.

## TX unlock: read this

Most custom firmwares let you **transmit outside 2 m / 70 cm**. Two problems:

1. **Legal:** you need a licence that covers *that frequency, service and equipment type*. A ham licence doesn't cover marine, air, GMRS, business or public-safety bands, and neither does any other ham-radio permission.
2. **Technical:** the UV-K5's low-pass filtering is designed for its main bands. Transmitting elsewhere can produce **strong harmonics/spurs** that interfere with other services.

**Keep TX locked to your ham bands.** Most firmwares have a setting for this (e.g. "F Lock" region options).

---

## Going back to stock

Flash the stock `.bin` for your hardware version the same way (bootloader mode → flasher). Keep a copy of it in this repo's `firmware/` folder.
