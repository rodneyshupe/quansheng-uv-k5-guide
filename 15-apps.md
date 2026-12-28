# 15 · F4HWN Fusion Apps

This chapter explains how to use the overlay apps on a **UV-K5 V3 or UV-K1** running **F4HWN Fusion v8.0.0**. It covers the apps installed in the [Quick Start](00-quick-start.md#step-8-install-from-the-catalog) in detail, then the rest of the catalog more briefly. Every app has its own page in the F4HWN wiki, linked from its heading; the wiki is the authority if anything here disagrees with it.

**Key names.** The wiki writes the menu key as **M**; this guide calls it **MENU**. "▲ / ▼" means the navigation keys: **UP / DOWN** on a UV-K5 V3, **LEFT / RIGHT** on a UV-K1 (the hidden menu's **SetNav** setting decides which).

## How apps work

- **Official apps** come from UV Studio's catalog: **UV Tools → Apps → Catalog**, then **Install** (or **Install all**). Pick the catalog for your firmware version, v8.0.0.
- **Community apps** aren't in the official catalog. You download (or build) a `.app` file and install it in a free slot from UV Studio's Apps view. F4HWN hasn't reviewed them, so treat them as experimental.
- **Launch:** **F + 7** opens the launcher. Pick an app with **▲ / ▼** (or type its number) and press **MENU**. In most apps **EXIT** closes the app.
- **One app at a time.** An app takes over the radio while it runs. Most receive apps listen on the frequency the VFO was set to when you launched them, so **tune first, then launch**.
- **Firmware version:** apps are built for one firmware version. After a firmware update, reinstall every app from the new catalog. Reinstalling or updating an app can erase its saved history (ACARS RX, for example).
- **Space:** apps share 768 KiB of external flash. All 51 official apps fit, but Bad Apple alone takes 184 KiB.

## Apps on this radio

| App | Source | Transmits? | Manual |
|-----|--------|------------|--------|
| [Spectrum](#spectrum) | Official | No | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Spectrum-analyzer) |
| [Ch Spectrum](#ch-spectrum-community) | Community | No | [README](https://github.com/Oraaaaange/uvk1-ch-spectrum-scanner/blob/main/README.md) |
| [ChannelBook](#channelbook) | Official | No | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ChannelBook) |
| [Broadcast FM](#broadcast-fm) | Official | No | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/FM-broadcast-radio-receiver) |
| [AIS RX](#ais-rx) | Official | No | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-AIS-RX) |
| [DSC RX](#dsc-rx) | Official | No | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ATIS-DSC-RX) |
| [ATIS RX](#atis-rx) | Official | No | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ATIS-RX) |
| [Marine VHF](#marine-vhf-community) | Community | **Yes**, unless built receive-only | [README](https://github.com/Nosen92/F4HWN-app-Marine-VHF) |
| [ACARS RX](#acars-rx) | Official | No | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ACARS-RX) |
| [Sonde](#sonde) | Official | No | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-Sonde) |
| [GeoNav](#geonav) | Official | No | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-GeoNav) |
| [AirCopy](#aircopy) | Official | **Yes**, over the air | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/AirCopy) |
| [SystemInfo](#systeminfo) | Official | No | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-SystemInfo) |
| [Breakout](#breakout) | Official | No | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-Breakout) |

---

## Finding signals

### Spectrum

[Wiki: Spectrum analyzer](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Spectrum-analyzer)

Sweeps a range of frequencies and draws one bar per frequency, so you can see where the activity is. A dotted trigger line marks the squelch level: when a bar rises above it, the sweep stops and you hear the signal. It doesn't transmit, even when you press PTT.

**Start:** tune the VFO near the band you want (the sweep is centred there), then press **F + 5**, or open **Spectrum** from **F + 7**. **F + 5** does nothing until the app is installed.

**Screen:**
- **Top left:** the trigger mode, then the number of bars and the step.
- **Top centre:** the frequency of the strongest signal.
- **Top right:** modulation and bandwidth.
- **Bottom:** the lower limit, the scroll step and the upper limit.

**Keys on the sweep screen:**

| Key | Does |
|-----|------|
| **1 / 7** | Wider / narrower step between bars |
| **2 / 8** | Larger / smaller step for **▲ / ▼** |
| **▲ / ▼** | Move the window up or down. While it's stopped on a signal, resumes the sweep in that direction |
| **3 / 9** | MANUAL: raise or lower the top of the graph (`dbMax`). AUTO: cycle sensitivity WEAK / NORM / STRG |
| **4** | Change the number of bars |
| **5** | Type the lower sweep frequency in MHz (**\*** is the decimal point) |
| **6** | Receiver bandwidth |
| **0** | Modulation: FM, AM or USB |
| **\* / F** | Raise / lower the squelch trigger by 1 dB (MANUAL mode) |
| **MENU** (short) | Switch AUTO / MANUAL trigger |
| **MENU** (long) | Reset the analyzer to its defaults |
| **Side key 1** | Leave the current frequency out of the sweep |
| **Side key 2** | Backlight |
| **PTT** | Open the detail monitor for the frequency at the top. Doesn't transmit |
| **EXIT** | Save settings and leave |

**Trigger modes:**
- **AUTO** sets the trigger above the noise floor: `A:WEAK` +12 dB, `A:NORM` +8 dB (the default), `A:STRG` +5 dB. If AUTO can't settle on your local noise, use MANUAL.
- **MANUAL** shows `M <level>/<trigger>`, and you move the trigger with **\* / F**.

**Detail monitor** (after **PTT**): a signal gauge in S-units and dBm (for example `S: 6 -88 dBm`), with the receiver's gain stages. **MENU** picks LNAs, LNA or PGA, and **▲ / ▼** adjusts it. **Side key 1** forces the squelch open. **EXIT** goes back to the sweep; a second **EXIT** saves and leaves.

**What's saved on EXIT:** step, number of bars, bandwidth, trigger mode, AUTO sensitivity and the MANUAL trigger level. Not saved: `dbMax`, the window position, the scroll step, modulation, backlight, the excluded frequencies and the gain values.

**Tips:**
- The sweep changes direction each pass.
- If you set a scan range (ScnRng) before launching, it sweeps between those limits instead, with up to 15 excluded frequencies.
- Signal levels on the V3 / UV-K1 (BK4829 chip) aren't comparable with readings from an older UV-K5.

### Ch Spectrum (community)

[README: Ch Spectrum 2.0](https://github.com/Oraaaaange/uvk1-ch-spectrum-scanner/blob/main/README.md) · Apache 2.0 licence

A spectrum view of your **memory channels** instead of a frequency range. It draws one bar per channel, either all channels or one scan list, and stops on the first channel above the squelch to play it. Handy for seeing at a glance which of a profile's channels are busy. It's receive-only.

**Install:** this isn't in the official catalog. The README explains building `ChSpectrum.app` from source with the F4HWN app tools; install the file from UV Studio's Apps view. It needs firmware with app API level 4, and the author tested it on a UV-K1.

**Screen:**
- **Status bar:** the scan list (`L:ALL`, `L:3`), squelch, the cursor channel's frequency, `RX` or `MON`, and FM or AM.
- **Top row:** cursor position, channel number and name, and signal level in dBm.
- **Bars:** one per channel (two rows past 64 channels). A dashed line is the squelch; ticks mark channels with no signal.

**Keys:**

| Key | Does |
|-----|------|
| **▲ / ▼** | Move the cursor one channel (hold to repeat; wraps round and changes page) |
| **1 / 2** | Previous / next page (up to 128 channels a page) |
| **3 / \*** | Previous / next scan list (ALL, 1–24; empty lists are skipped) |
| **# / 9** | Squelch up / down in 2 dB steps |
| **0** | FM or AM |
| **5** | Monitor: stay on the cursor channel with audio open. Press again to resume scanning |
| **MENU** | Select the cursor channel on the VFO and leave |
| **EXIT** | Leave |

**How it scans:** it sweeps the current page only. On a signal above squelch it stops, opens the audio and shows `RX`. About a quarter of a second after the signal drops, it mutes and carries on.

**Saved:** the scan list, squelch and FM/AM choice.

**Caveats:**
- It uses the FM/AM setting from **0** for every channel, not each channel's own mode. For an airband list, press **0** for AM.
- Squelch works on signal strength only.
- If reception seems odd after leaving, turn the radio off and on.

### ChannelBook

[Wiki: ChannelBook](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ChannelBook)

A browser for the active profile's channels ([14 · Multi-Profile Setup](14-multi-profile.md)). With up to 1024 channels a profile, this is faster than stepping through memories one by one. It only reads; it doesn't write to the flash while it runs.

It has three directories, and empty groups are hidden:
- **Scan lists:** each named or used scan list, with how many channels it holds.
- **Alphanum index:** named channels grouped by first character. Unnamed ones are under `NO NAME`.
- **Mem num index:** channels in ranges such as `0001-0100`.

**Keys:**

| Key | Does |
|-----|------|
| **▲ / ▼** | Move through directories, groups or channels (hold to repeat) |
| **F** | Switch directory: scan lists, alphanumeric, memory number |
| **MENU** | Open a group, confirm a typed number, or use the selected channel |
| **0–9** | Type a memory number directly |
| **\*** | Delete the last digit typed |
| **EXIT** | Delete a digit, go back to the directory, or quit |

The channel list shows five channels at a time, with name and frequency. The channel you choose becomes the active memory when you leave. Next time you open it, it returns to where you were.

---

## Broadcast radio

### Broadcast FM

[Wiki: FM broadcast radio receiver](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/FM-broadcast-radio-receiver)

FM broadcast radio from 76 to 108 MHz, on a separate receiver chip (BK1080). It has a VFO, 48 memories and station scanning. There's no RDS (station names). While it runs, it doesn't monitor your normal channels.

**Start:** **F + 0**, a long press of **0**, or **F + 7**. Without the app installed, those keys give a double error beep.

**Bands:** a long press of **1** cycles 87.5–108 MHz, 76–108, 76–90 and 64–76. The range is shown bottom left. **Use 87.5–108 MHz in Canada and the US.** Tuning, scanning and memories only work inside the selected range.

**Keys:**

| Key | Does |
|-----|------|
| **F + 3** or long **3** | Switch VFO / memory (MR) mode |
| Number keys (VFO) | Type a frequency: **9 2 9** tunes 92.9 MHz |
| **▲ / ▼** | VFO: step 100 kHz. MR: next or previous memory |
| **MENU** (VFO) | Save the frequency: pick a memory with **▲ / ▼**, then **MENU** |
| **0 1**–**4 8** (MR) | Go to that memory |
| **MENU** (MR) | Delete that memory |
| **\*** (short) | Manual scan: up from the current frequency to the next station |
| **F + \*** or long **\*** | Auto scan |
| **▲ / ▼** while scanning | Carry on scanning in that direction |
| **EXIT** | Stop a scan; otherwise leave the app |

**Watch out:** auto scan **deletes all 48 memories** and fills them with the stations it finds. To keep a hand-made list, use manual scan and save stations yourself.

---

## Marine

These help you put names to what you hear on marine VHF ([07 · Marine VHF Listening](07-marine-vhf.md)). They're decoders: the speaker isn't needed, and the three official apps never transmit.

### AIS RX

[Wiki: AIS RX](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-AIS-RX)

Decodes AIS, the position reports ships send automatically: the same data MarineTraffic shows. It keeps the eight most recent vessels and combines each ship's position reports with its name and voyage data.

**Start:**
1. In VFO mode, set **FM** and tune **161.975 MHz** (AIS 1) or **162.025 MHz** (AIS 2). The wiki says AIS 1 is the one that's been tested.
2. Open **AIS RX** from **F + 7**. Until the first ship arrives, the bottom row shows sync and valid-CRC counters, which show whether anything is being heard.

**Shows** (depending on what each ship sends): MMSI, name, navigation status, latitude and longitude, speed and course over ground, heading, destination, and the age of the last report.

**Keys:**

| Key | Does |
|-----|------|
| **▲ / ▼** (hold) | Scroll the selected ship's details |
| **▲ / ▼** at the first or last row | Newer or older ship |
| **\*** | Normal or compact view (saved) |
| **1** | Raw audio on or off (saved; off by default). It isn't squelched, so you hear hiss and the data buzz |
| **MENU** | Hold the list (a padlock shows) so ships don't reorder while you read. Press again to release |
| **2** | Clear the list and counters |
| **EXIT** | Leave |

**Never transmit on the AIS channels.** They're protected maritime safety channels.

**Where:** anywhere with a view of the harbour. From the seawall or Canada Place you'll usually pick up ships at anchor in English Bay.

### DSC RX

[Wiki: DSC RX](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ATIS-DSC-RX)

Decodes Digital Selective Calling on **marine Ch 70 (156.525 MHz)**: the digital calls a marine radio sends for distress, urgency, safety, routine and test calls. It shows the caller's MMSI and country, who was called, the proposed working channel and, for distress calls, the nature of distress, the time and the position. It keeps the last six calls.

**Start:** set **FM**, tune **156.525 MHz**, then open **DSC RX** from **F + 7**. `WAIT` and `CH 70` stay on screen until the first valid call. Ch 70 is quiet most of the time, so expect to leave it running.

**Keys:**

| Key | Does |
|-----|------|
| **▲ / ▼** | Newer or older call |
| **1** | Speaker on or off (saved; off by default) |
| **2** | Clear the list |
| **EXIT** | Leave |

**Alerts:** a distress or urgency call inverts the screen, lights the green LED and beeps, even with the speaker off.

The country is worked out from the MMSI and is only a convenience; the nine-digit MMSI is the real identity. **Never transmit on Ch 70.** False distress calls can start a rescue and are illegal.

### ATIS RX

[Wiki: ATIS RX](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ATIS-RX)

Decodes the short ATIS identity burst that boats on **European inland waterways** send when they release the PTT, and shows the ten-digit identity and, where it can, the callsign and country. This isn't an airport's spoken ATIS weather broadcast. ATIS is a European system, so you're unlikely to hear it in Canada; it's on this radio for completeness.

**Start:** set **FM** on an inland-waterway working channel, then open **ATIS RX** from **F + 7**.

**Shows:** callsign or identity, country, signal level, how often it was heard, how long ago, the frequency and the marine channel number. It keeps eight stations, only while the app is open.

**Keys:** **▲ / ▼** newer or older station; **1** speaker on or off (saved; off by default); **2** clear the list; **EXIT** leave.

### Marine VHF (community)

[README: Marine VHF for F4HWN Fusion](https://github.com/Nosen92/F4HWN-app-Marine-VHF) · Apache 2.0 licence · marked experimental

Turns the radio into a simple marine VHF set, styled after a dedicated marine handheld: a big channel number, the international marine channels only (ITU Appendix 18), and dual watch on Ch 16. On first start it sets the VFO to Ch 16 and restarts.

**Install:** download `MarineVHF.app` from the project's Releases page and install it in a free slot from UV Studio's Apps view.

**Keys:**

| Key | Does |
|-----|------|
| **▲ / ▼** | Channel up / down |
| **0–9** | Type a channel number |
| **MENU** | Jump to Ch 16, and back |
| **F** | Dual watch with Ch 16 on or off (needs squelch above 0) |
| **\*** | High or low power |
| **Side key 1** (hold) | Monitor: open the squelch |
| **EXIT** | Leave |

**This app transmits.** In Canada, transmitting on marine VHF needs the Restricted Operator Certificate (Maritime) **and** a certified marine radio, which the UV-K5 isn't ([07](07-marine-vhf.md)). Use it for listening only, and keep PTT in mind. The README explains building a receive-only version (`MARINE_TX=0 ./build.sh`), which is the safer choice.

The channel list uses international channels, so it may not match the Canadian channel plan in every detail. Check unusual channels against [11 · Frequency Quick Reference](11-frequency-reference.md).

---

## Airband

### ACARS RX

[Wiki: ACARS RX](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ACARS-RX)

Decodes ACARS, the short text messages aircraft exchange with their airlines on VHF airband: position reports, engine data, gate and weather requests. Messages are terse and many fields are airline-specific, so not everything will make sense. It's receive-only.

**Start:**
1. In VFO mode, set **AM** and tune an active ACARS frequency. **131.550 MHz** is the main North American ACARS channel; **130.025** and **129.125** MHz are also used. Use the spectrum analyzer if you're not sure which is busy.
2. Open **ACARS RX** from **F + 7**.

Near YVR, or anywhere with a clear view of the sky, you should see messages within minutes.

**Screen:**
- **Heading:** the aircraft's address (registration) and, when sent, the flight number.
- **Body:** the message label and text. Known message types (link tests, media advisories, ATS messages) are decoded; anything else shows only in the raw view.
- **Counter:** the selected message and the total, for example `2/30`.
- **Bottom line:** signal level, valid messages (`RX`) and messages repaired before the checksum passed (`FIX`). Before the first message it shows the audio level (`ADC`), headers found (`SYN`) and checksum and parity failures (`CRC`, `PAR`). A changing ADC with SYN at 0 means audio is arriving but the decoder hasn't locked on yet.

**Keys:**

| Key | Does |
|-----|------|
| **▲ / ▼** | Scroll the message; at the end, go to the newer or older message |
| **\*** | Three-row or compact four-row view (saved) |
| **F** | Decoded or raw view |
| **1** | Audio on or off (saved). The speaker only opens once an ACARS header is recognised |
| **2** | Clear the history, in flash too, and the counters |
| **EXIT** | Leave |

**History:** about 30 to 200 messages, depending on length, are stored in flash and survive EXIT and power-off. When it's full, the oldest half is dropped. **Reinstalling or updating the app erases the history.**

---

## Weather balloons

### Sonde

[Wiki: Sonde](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-Sonde)

Decodes the radiosondes that weather balloons carry, in the **400–406 MHz** band. It covers the Meteomodem M10 and M20, the MRZ-N1 / MP3-H1 and the Vaisala RS41. In **Auto** mode it works out which type is on the air. It's receive-only.

**Start:**
1. Find a sonde frequency. Weather services launch twice a day (around 00:00 and 12:00 UTC), and [SondeHub](https://sondehub.org/) shows balloons in flight and their frequencies.
2. In VFO mode, set **FM wide** and tune that frequency.
3. Open **Sonde** from **F + 7**. The title bar shows the mode and the decoder, for example `Auto M10`.

**Screen:** the sonde's serial number at the top, then its position (or `no position`), altitude and climb rate, speed and heading, and temperature and humidity (or battery voltage on an RS41). The bottom line shows frequency, signal level, frames decoded and attenuation. The green LED flashes twice for each good frame.

**Keys:**

| Key | Does |
|-----|------|
| **▲ / ▼**, or **0** / **F 0** | Choose M10, M20, MRZ, RS41 or Auto |
| **1** | Speaker on or off |
| **2** / **F 2** | Tune 5 kHz up / down (up to 50 kHz from the VFO frequency) |
| **3** / **F 3** | Next / previous attenuation step, if a nearby sonde overloads the receiver |
| **4** | Back to the VFO frequency |
| **5** | Beep for each decoded frame, on or off |
| **7** | Show the position as a QR code (needs the **QR Map** app) |
| **MENU** | Open the position in **GeoNav** |
| **EXIT** | Leave |

**Auto mode** tries each type for 2.5 seconds, stays on the one that decodes, and searches again after 10 seconds without a frame. Mode, speaker, beep, offset and attenuation are saved.

The catalog also has single-type apps (**Sonde M10**, **M20**, **MRZ**, **RS41**); this one replaces them.

### GeoNav

[Wiki: GeoNav](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-GeoNav)

Points you towards a target: a sonde decoded by **Sonde**, or a station heard by **APRS**. It shows the bearing and distance from where you are.

**Set your position first.** GeoNav needs to know where you are. Enter your latitude and longitude in the APRS app's profile, or use a recent position from K5Viewer. Without one it can't work out a bearing.

**Start:** in Sonde (or APRS), once a position has been decoded, press **MENU**. Opening GeoNav from the launcher on its own just shows `NO TARGET`.

**Screen:**
- **Left:** a north-up compass dial, with a line pointing to the target and a dotted range ring.
- **Right:** distance in large digits, bearing (`AZ`, in degrees and as a compass point), the target's altitude, the elevation angle (`EL`) and the range ring's radius (`SCALE`).
- **Status line:** the sonde ID or APRS callsign.

**Keys:** **EXIT** goes back to Sonde or APRS. There are no other keys.

**Limitation:** only one app runs at a time, so the target is a snapshot from when you pressed **MENU**. Your own position updates, but the target doesn't. **EXIT** to Sonde for a fresh fix, then **MENU** again.

---

## Utilities

### AirCopy

[Wiki: AirCopy](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/AirCopy)

Copies channels and settings from one radio to another, over the air or by cable. It's the quickest way to set up a second radio identically, for example after loading the profiles on one.

**Both radios need the same firmware version and the same AirCopy version.** It doesn't talk to the AirCopy from older firmware.

**What it copies:**
- **Channels:** any range of the 1024 memories, in blocks of 128, with names and settings.
- **Settings**, or **everything** (channels and settings).
- **FLASH 2M** (cable only): the whole external flash: firmware slots, apps, logs, logo, every profile.

The receiving radio keeps its own calibration.

**Over the air, it transmits.** It uses **434.500 MHz**, narrow FM, at the lowest power (LOW1), and both radios transmit, since the receiver acknowledges each block. 434.5 MHz is in the 70 cm ham band, so in Canada you need an amateur licence to use it over the air. The cable needs no licence.

**Cable:** connect the two radios' programming ports, TX of each to RX of the other, and ground to ground (3.3 V serial).

**Copy steps:**
1. Open **AirCopy** from **F + 7** on both radios.
2. Press **1** to set the direction: **RX** on the radio receiving, **TX** on the one sending.
3. Press **2** to choose **AIR** or **LINK** (cable).
4. Use **▲ / ▼** to pick the same range on both radios.
5. Press **MENU** on the receiving radio first, then on the sending one.
6. Wait for both screens to finish. **EXIT** cancels; press again to leave.

If you copied settings, the receiving radio asks you to turn it off and on.

**Progress bar:** empty = not done yet, hatched = already the same on both radios (skipped), solid = copied. `ER` / `RT` counters appear after an error or retry. Only blocks that differ are sent, so repeat copies are fast.

**FLASH 2M** replaces almost everything on the receiving radio. **Back up its external flash in UV Studio first**, and don't turn off or disconnect either radio during the copy. If it stops early, run it again before using the radio. Steps: choose **LINK** then **FLASH 2M** on both; press **MENU** on the receiver, read the warning, press **MENU** again; press **MENU** on the sender; when it finishes, press **EXIT** on the receiver, which restarts with the copied data.

**If it won't connect:** check the firmware and AirCopy versions match, both radios show the same link and range with opposite directions, and the receiver was started first. Over the air, move the radios closer or away from interference; by cable, check TX and RX are crossed and ground is connected.

### SystemInfo

[Wiki: SystemInfo](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-SystemInfo)

A scrolling report on the radio and firmware. It only reads; it doesn't change anything. It's more detailed than the built-in **SysInf** menu item.

| Section | Shows |
|---------|-------|
| FIRMWARE | Edition, version, build date and commit |
| SYSTEM | Processor, app interface version, uptime, temperature, last reset reason, flash and RAM use |
| BATTERY | Voltage, estimated percentage and battery type setting |
| MEMORY | Channels and scan lists used; channel counts by band, mode, bandwidth and tone type |
| IDENTITY | The processor's unique ID |
| CODE / WIKI | QR codes for the firmware project and its documentation |

**Keys:** **▲ / ▼** scroll (hold to repeat); **EXIT** leaves. Battery, uptime and temperature update while on screen.

Useful after an upgrade, to check the version, and after loading profiles, to check the channel counts look right.

---

## Games

### Breakout

[Wiki: Breakout](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-Breakout)

Brick-breaking game: 18 bricks and five balls. Clearing the wall starts the next level and gives an extra ball.

**Keys:** **4** or **▲** paddle left; **0** or **▼** paddle right; **MENU** pause, resume, or start a new game after `GAME OVER`; **EXIT** leave. The game isn't saved when you leave, and it pauses if the screen saver comes on.

---

## The rest of the catalog

The other official v8.0.0 apps, briefly. Each has a page in the [F4HWN wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Overlay-applications) with its keys. [04 · Add-on apps](04-custom-firmware.md#add-on-apps-v3--uv-k1-f4hwn-fusion) has the full catalog list.

**Receive and decode:**
- **Spectrum3D:** a scrolling 3D view of the spectrum.
- **POCSAG RX:** pager messages at 512 and 1200 baud.
- **EPIRB 406** / **Scan 406:** decode 406 MHz distress-beacon bursts / scan the beacon channels and pass bursts to EPIRB 406. Real beacon activations are rare.
- **CW Decode:** decodes Morse code on screen.
- **AF Scope** / **AF Spectro:** an oscilloscope / audio spectrum and sonogram of what you're hearing. **MENU** switches between them.
- **Fox Hunt** / **Sig Finder:** signal-strength aids for tracking down a transmitter. Sig Finder also detects distress homing signals.
- **QR Map:** shows a position from Sonde or APRS as a QR code that opens a map on your phone.
- **RF Log:** the log of received and transmitted signals (newest 512). Turn the **RfLog** menu setting on first.

**These transmit**, and need a licence that covers the frequency, normally an amateur licence ([09](09-ham-radio.md)):
- **APRS:** APRS receive, position beacons, messages and digipeater. Receiving is fine without a licence; leave **AprsAk** and **AprsBn** off, because they transmit on their own.
- **KISS TNC:** a packet modem over USB-C, for APRSdroid and similar apps.
- **CW Keyer**, **CW Mem**, **CW USB:** send Morse from the PTT or side keys, from stored messages, or from a USB-C key or paddle.
- **Beacon:** a Morse beacon, for fox hunts.
- **SSTV:** sends the boot logo as a picture, and receives black-and-white SSTV.
- **ToneCall:** selective-calling tone sequences (ZVEI or CCIR).
- **Beam:** sends one channel to another radio.
- **PMR446:** Europe's licence-free 446 MHz walkie-talkie channels. **Don't transmit on it in North America**, where 446 MHz is a ham band.

**Utilities:** **CW Mem Edit** (edit CW Mem's messages and your callsign), **CW Trainer** (Morse practice, no transmitting), **Flash Map** (what's in the external flash) and **Resistor** (colour-code calculator).

**Games and demos:** Hell Maze, Minesweeper, Rapid Roll, Snake, Sokoban, Space Impact, Tetris, Cube3D, Plasma and Bad Apple (a 3-minute animation, and the largest app).

## Sources

- F4HWN wiki, v8.0.0: [Overlay applications](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Overlay-applications) and the app pages linked above.
- Community apps: [Ch Spectrum](https://github.com/Oraaaaange/uvk1-ch-spectrum-scanner) by Oraaaaange; [Marine VHF](https://github.com/Nosen92/F4HWN-app-Marine-VHF) by Nosen92.
- ACARS frequencies: general North American usage, not from the F4HWN wiki.
