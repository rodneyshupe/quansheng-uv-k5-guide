# 00 · Quick Start: UV-K5 V3 to F4HWN Fusion v8

This chapter takes a **UV-K5 V3 or UV-K1** from the box to F4HWN Fusion v8.0.0, with apps installed and five channel profiles loaded. It then walks through everyday use. Each step links to the chapter with more detail.

> ⚠️ **This is for the V3 / UV-K1 only.** The original UV-K5 (DP32G030 chip) needs different firmware and can't run Fusion. Check yours first: [04 · Step 0](04-custom-firmware.md#step-0-identify-your-hardware).
>
> **Receiving is fine; transmitting needs authorization.** Step 6 locks transmit off until you decide otherwise.

**Time:** about an hour for Parts 1 and 2, plus 15 minutes per profile in Part 3.

## What you need

| Item | Notes |
|------|-------|
| UV-K5 V3 or UV-K1, charged | A flat battery during flashing is the one thing to avoid |
| Data cable | A USB-C cable that carries data (not a charge-only cable), or a Kenwood-style 2-pin (K-plug) USB programming cable. Push the K-plug in **firmly** ([03](03-programming-chirp.md#1-the-programming-cable)) |
| Computer with **Chrome or Edge** | UV Studio needs Web Serial. Safari doesn't have it |
| [UV Studio](https://armel.github.io/uvstudio/) | Runs in the browser; nothing to install. Flashes firmware, backs up, installs apps |
| [CHIRP-next](https://chirpmyradio.com) | Programs the channels ([03](03-programming-chirp.md#2-install-chirp)) |
| From the [F4HWN v8.0.0 release](https://github.com/armel/uv-k1-k5v3-firmware-custom/releases/tag/v8.0.0) | `f4hwn.fusion.v8.0.0.bin` (firmware; UV Studio can also fetch it) and `f4hwn.chirp.k1-k5v3.v8.0.0.py` (CHIRP driver; also in this repo's [chirp/](chirp/) folder) |
| This repo's channel files | [chirp/](chirp/): one CSV per profile ([what's in them](chirp/README.md)) |

**On the radio, menus all work the same way:** **MENU** opens the menu, **▲ / ▼** move, **MENU** selects an item, **▲ / ▼** change its value, **MENU** confirms, and **EXIT** backs out.

---

## Part 1: Put F4HWN Fusion v8 on the radio

### Step 1: Save the factory channels

The factory firmware's settings won't survive the change, so keep a copy first.

1. Turn the radio on normally and connect the cable.
2. In CHIRP: **Radio → Download From Radio**. Choose **Quansheng**, **UV-K5**, and your cable's port (`cu.usbserial…` or `cu.wchusbserial…` on a Mac).
3. **File → Save As…** and save the image, e.g. `Quansheng_UV-K5_YYYYMMDD.img`.
4. Optional: **File → Export** to a CSV, so you can read the channels without CHIRP.

Keep both files with the radio's other backups (this repo uses `Radios/<radio name>/`). The 17 factory channels are also in this repo, in [chirp/default-channels.csv](chirp/default-channels.csv) ([02 · Factory channels](02-basic-operation.md#factory-channels)).

### Step 2: Put the radio in flash mode

1. **Turn the radio off.**
2. **Hold PTT** and turn the radio on. Keep holding PTT until it's on, then release. No side key is needed.
3. Connect (or reconnect) the cable.

The radio is now in flash mode (DFU).

### Step 3: Flash the firmware

1. Open [UV Studio](https://armel.github.io/uvstudio/) in Chrome or Edge.
2. Go to **UV Tools → Flash Firmware**.
3. Choose **v8.0.0 Fusion** from the catalog, or select your downloaded `f4hwn.fusion.v8.0.0.bin`.
4. Click **Flash firmware** and pick the cable's serial port.
5. When the write finishes, the radio restarts by itself. **Leave the cable connected.**
6. UV Studio asks for permission to use the restarted radio's port: select it. It then writes the **firmware assets** (fonts, menu text, icons) and verifies them. Wait until it says it's finished.
7. On first boot the radio shows **Init Main** while it copies the firmware into its Main slot. **Don't switch it off** during this.

If the assets step gets interrupted, reconnect with the radio on normally and choose **Install firmware assets** in UV Studio.

**Never use Quansheng's own programming software (CPS) on the radio after this.** It overwrites the custom settings.

### Step 4: Back up calibration and the whole flash

Calibration is unique to your radio and can't be replaced from another one ([04 · Step 1](04-custom-firmware.md#step-1-back-up-calibration)). Do this before anything else.

1. With the radio on normally and connected, go to **UV Tools → Calibration**.
2. Click **Read calibration data**, then **Download calibration backup**.
3. Rename the file with the date and the serial number printed under the battery, e.g. `calibration-YYYYMMDD.dat`, and save it in this repo **and** somewhere else.
4. Go to **UV Tools → External Flash**. Click **Read external flash**, then **Download external-flash.bin**. This 2 MiB file holds everything: firmware slots, all five profiles, apps and calibration.

### Step 5: Reset the settings and set the key layout

Coming from factory firmware, F4HWN needs a full settings reset. The reset and the key layout are both in the **hidden menu**, which opens only at power-on.

1. **Turn the radio off.**
2. **Hold PTT and side key 1** and turn the radio on. Release both keys once it's on.
3. Press **MENU**, go to **Reset**, choose **ALL** and confirm. This clears channels and radio settings. Your Step 4 backups cover you if anything goes wrong.
4. If the radio restarts, open the hidden menu again (steps 1–2).
5. Go to **SetNav** and choose **UP DOWN UV-K5(8)** for a UV-K5 V3, or **LEFT RIGHT UV-K1** for a UV-K1. This sets which keys move through menus and lists.

### Step 6: Lock transmit

Still in the hidden menu (open it again if you've left it):

1. Go to **F Lock**.
2. Choose **DISABLE ALL** (the radio won't transmit anywhere) or, if you hold a Canadian amateur licence, **CA HAM** (144–148 and 430–450 MHz only). In the US, the equivalent is **FCC HAM**.
3. **EXIT** and turn the radio off and on.

Every listening profile in Part 3 assumes this is set. See [Transmit protection](14-multi-profile.md#other-settings-to-check-in-each-bank).

### Step 7: Check it worked

Press **MENU → SysInf**. The first page should show **v8.0.0** and **Fusion**, with **SLOT M** and **CFG M**. If it doesn't, see [12 · Flashing](12-troubleshooting.md#flashing).

---

## Part 2: Install the apps

Fusion's extra features, including the spectrum analyzer, are apps that you install separately ([04 · Add-on apps](04-custom-firmware.md#add-on-apps-v3--uv-k1-f4hwn-fusion)).

### Step 8: Install from the catalog

1. Turn the radio on normally and connect it.
2. In UV Studio, open **UV Tools → Apps**, then **Catalog**. Make sure it's the **v8.0.0** catalog.
3. Either click **Install all** (all 51 official apps fit), or choose **Install** on the apps you want.
4. Check the **Installed** tab when it finishes.

These are the apps used in this guide. The first twelve are in the official catalog. **Ch Spectrum** and **Marine VHF** are community apps: download the `.app` file from the project's page and install it in a free slot from the Apps view. [15 · F4HWN Fusion Apps](15-apps.md) explains each one in detail.

| App | What it does | Manual |
|-----|--------------|--------|
| **Spectrum** | Spectrum analyzer: shows activity across a band. **F + 5** does nothing until it's installed | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Spectrum-analyzer) |
| **Ch Spectrum** | Community. Spectrum view of your memory channels or one scan list; stops on the busy one | [README](https://github.com/Oraaaaange/uvk1-ch-spectrum-scanner/blob/main/README.md) |
| **ChannelBook** | Browse a profile's channels by scan list, name or memory number | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ChannelBook) |
| **Broadcast FM** | FM radio, 87.5–108 MHz, with 48 presets and station scan | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/FM-broadcast-radio-receiver) |
| **AIS RX** | Ship names, positions and courses from AIS (161.975 MHz) | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-AIS-RX) |
| **DSC RX** | Marine digital calls on Ch 70, including distress alerts | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ATIS-DSC-RX) |
| **ATIS RX** | Boat identities on European inland waterways; rarely heard here | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ATIS-RX) |
| **Marine VHF** | Community. Simple marine-radio screen with Ch 16 dual watch. **Can transmit**: listen only | [README](https://github.com/Nosen92/F4HWN-app-Marine-VHF) |
| **ACARS RX** | Text messages from aircraft on airband (AM, 131.550 MHz) | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-ACARS-RX) |
| **Sonde** | Weather-balloon radiosondes, 400–406 MHz: position, altitude, temperature | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-Sonde) |
| **GeoNav** | Bearing and distance to a sonde or APRS station, opened from Sonde | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-GeoNav) |
| **AirCopy** | Copy channels and settings to a second radio, by cable or over the air (transmits on 434.5 MHz) | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/AirCopy) |
| **SystemInfo** | Firmware version, battery, memory and channel counts | [Wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-SystemInfo) |

### Step 9: Try one

Press **F + 7** to open the app launcher. Pick an app with **▲ / ▼** (or type its number) and press **MENU**. **EXIT** goes back to the launcher, and **EXIT** again to the radio.

Apps are tied to the firmware version. After any future firmware update, reinstall them from the new release's catalog.

---

## Part 3: Load the channels and profiles

The radio holds **five profiles** (configuration banks): **CFG M** and **CFG 1** to **CFG 4**. Each has its own channels, scan lists and settings ([14 · How banks work](14-multi-profile.md#how-banks-work)). CHIRP always reads and writes **the profile that's active on the radio**, so you load them one at a time.

### Step 10: Set up CHIRP

1. Install CHIRP-next and open it.
2. Turn on **Help → Developer Mode** and restart CHIRP if it asks.
3. **File → Load Module** and choose `f4hwn.chirp.k1-k5v3.v8.0.0.py`. Load it again each time you start CHIRP.

Always use the driver from the same release as the firmware ([03 · Drivers](03-programming-chirp.md#4-drivers-for-custom-firmware)).

### Step 11: Choose what goes in each profile

This repo has a ready-made Vancouver set ([Vancouver Monitoring & Scanning](vancouver-monitoring.md#the-five-profiles)). Use it, or swap in your own files:

| Profile | Contents | File | Scan lists |
|---------|----------|------|------------|
| **CFG M** | Everything: the full Vancouver list | [cfg-m-vancouver_bc_full.csv](chirp/profiles/cfg-m-vancouver_bc_full.csv) | 1 `MAR`, 2 `HAM`, 3 `AIR`, 4 `FRS` |
| **CFG 1** | False Creek ferries and marinas | [cfg-1-false-creek.csv](chirp/profiles/cfg-1-false-creek.csv) | 1 `MAR`, 2 `FRS` |
| **CFG 2** | Vancouver Harbour: floatplanes, heliport, SeaBus | [cfg-2-harbour.csv](chirp/profiles/cfg-2-harbour.csv) | 1 `AIR`, 2 `MAR`, 3 `FRS` |
| **CFG 3** | BC Ferries | [cfg-3-bc-ferries.csv](chirp/profiles/cfg-3-bc-ferries.csv) | 1 `MAR`, 2 `BCF` |
| **CFG 4** | Airports: YVR, Boundary Bay, Pitt Meadows, Langley, Abbotsford, Harbour | [cfg-4-airports.csv](chirp/profiles/cfg-4-airports.csv) | 1 `TWR`, 2 `APP`, 3 `ZBB`, 4 `YPK`, 5 `YNJ`, 6 `YXX`, 7 `YHC` |

CFG M holds the full list because it's the profile the radio starts in after a firmware update.

Not in Vancouver? Start with [frs.csv](chirp/frs.csv), the templates in [03](03-programming-chirp.md#csv-templates), and RepeaterBook for local repeaters.

### Step 12: Load one profile

Repeat this step for each profile, starting with **CFG M**.

**On the radio:**

1. **MENU → SetCfg**, choose the profile (e.g. **M**), press **MENU**, and at **SURE?** press **MENU** again. The status bar shows **CM** (or **C1**–**C4**).

**In CHIRP:**

2. **Radio → Download From Radio**. Choose **Quansheng**, **UV-K1 & UV-K5 V3 (F4HWN)**, and your port.
3. **File → Save As…** right away, named after the profile, e.g. `cfg-m-vancouver_bc_full.img`. This is that profile's backup.
4. **File → Open** the profile's CSV. It opens in its own tab, with one row per memory number. **Ignore row 0:** CHIRP's CSV format numbers memories from 0, so that row is always there and always empty. Empty rows also show where the file skips numbers.
5. Copy the channels across. CHIRP pastes into consecutive memories from the row you select, and these files have gaps (marine channels sit at their channel number, so Ch 16 is memory 16). So in the CSV tab, select from the first channel down to the last, **including the empty rows in between**, and copy. In the radio tab, select the memory with the same number as the first channel (for example 6) and paste. Then check a few: Ch 16 should be on memory 16, FRS 1 on 201. If they don't line up, paste each run of consecutive rows at its own starting memory instead.
6. **Name the scan lists.** Click **Settings** in the left-hand panel, then **Scan Lists**. Below the first few entries are 24 boxes, **Scan List Name 1** to **Scan List Name 24**. Type the profile's names from the table above, **3 characters at most** (for CFG M: 1 `MAR`, 2 `HAM`, 3 `AIR`, 4 `FRS`), and leave unused lists empty. On the same page:
   - **Default Scan Lists (ScList)** → the profile's main list, or **ALL**;
   - **Priority Channel Scan**, **Priority Channel 1** and **2** if you want them (Ch 16 for marine profiles, the tower for air profiles).
7. **View → Show Extra Fields** to show the **Scanlists** column. Set each channel's list from the tag at the end of its comment: `[L1 MAR]` → list 1, `[L2 FRS]` → list 2. Set channels tagged `[skip]` (ATIS, weather broadcasts) to **OFF**. CSV files can't carry scan lists, so this step is always manual. The dropdown may still say `List [1]` rather than `MAR [1]` until you upload and download again; the number is what counts.
8. *Optional:* turn on **TX Lock** for channels you won't transmit on. With **F Lock** set in [Step 6](#step-6-lock-transmit) (DISABLE ALL or CA HAM), airband, marine and FRS are already blocked, so this is extra protection in case F Lock is ever loosened. CSV files can't carry it, but you can set a whole block at once: click the first row, Shift-click the last (airband is 121–167 in every profile), open **Properties** and turn on **TX Lock**. Saving the profile's `.img` afterwards keeps it for next time.
9. In **Settings → Basic Settings**, set:
   - **Channel Display Mode (ChDisp)** → **NAME + FREQ**;
   - **Scan Resume Mode (ScnRev)** → **CARRIER**, 2–3 seconds (for example `CARRIER 02s:000ms`).
   - *Optional:* label the bank. The radio has no bank names, only **CM** or **C1**–**C4** in the status bar, but each bank keeps its own power-on message. Set **Message Line 1** and **Message Line 2** (12 characters each) and **Power On Display Message (POnMsg)** → **MESSAGE**. The message shows when the radio is switched on. Suggested lines:

     | Bank | Line 1 | Line 2 |
     |---|---|---|
     | CFG M | `CFG M` | `VANCOUVER` |
     | CFG 1 | `CFG 1` | `FALSE CREEK` |
     | CFG 2 | `CFG 2` | `HARBOUR` |
     | CFG 3 | `CFG 3` | `BC FERRIES` |
     | CFG 4 | `CFG 4` | `AIRPORTS` |
10. **Radio → Upload To Radio**. The radio restarts when it's done.
11. Check a few channels on the radio: names show, and the mode (AM for airband, FM for marine) is right.

[Vancouver Monitoring](vancouver-monitoring.md#settings-for-all-five-banks) lists the settings it uses in every profile, and [14](14-multi-profile.md#program-each-bank-with-chirp) explains the process in more depth.

### Step 13: Check the other profiles weren't touched

**The first time only:** after uploading CFG M, switch to CFG 1 (**MENU → SetCfg**) and check that it's still empty. If CFG M's channels appear there too, restore from your Step 4 backup (UV Studio: **External Flash → Restore external flash**) and see [14](14-multi-profile.md#program-each-bank-with-chirp).

Then repeat Step 12 for CFG 1 to CFG 4.

### Step 14: Back up the finished radio

In UV Studio: **External Flash → Read external flash → Download external-flash.bin**. Name it with the date. If anything goes wrong later, this puts every profile, app and setting back in one go.

**Setting up a second radio?** Flash it and install its apps (Parts 1 and 2), then for each profile, switch it to the same bank and upload the first radio's saved `.img` instead of repeating Step 12. Leave **Upload Calibration** unticked. Details in [14 · Copy a bank to a second radio](14-multi-profile.md#copy-a-bank-to-a-second-radio).

---

## Part 4: Using the radio

### The basics

| To | Do this |
|----|---------|
| Switch between frequency (VFO) and channel (memory) mode | **F + 3** |
| Tune a frequency | In VFO mode, type it on the keypad, e.g. `156800` for 156.800 MHz |
| Pick a channel | In memory mode, **▲ / ▼**, or type the memory number |
| Change profile | **MENU → SetCfg** → choose → **MENU** → **MENU** at **SURE?** |
| Squelch | **MENU → SQL**. Start at 2; use 1 for distant airband |
| Lock the keypad | Long-press **F** (the `#` key) |

The status bar always shows the active profile (**CM**, **C1** … **C4**). [02](02-basic-operation.md) covers the rest of the keys and menus.

### Scan a profile

1. Switch to memory mode (**F + 3**).
2. **Long-press \*** to start scanning the active scan list.
3. To change list: **long-press \*** again for the next list, or type **01**–**24** for a list, **25** for MIX (several lists together) or **00** for all channels.
4. **▲ / ▼** reverse direction.
5. Stopped on something noisy? **Long-press MENU** to skip that channel until you switch off.
6. **EXIT** stops and goes back to where you started; **PTT** or **MENU** stops and stays on the active channel. (PTT stops the scan; with F Lock set to DISABLE ALL it can't transmit.)

To put a channel in a list on the radio, select it in memory mode and **long-press 5**: each press steps OFF → 1 … 24 → ALL. More in [14 · Scan lists](14-multi-profile.md#scan-lists-inside-a-bank).

### Watch a priority channel

Set **ScPri** on and **PriCh1** to the channel you can't miss (Ch 16, or the tower). The scan keeps checking it while it works through the list. **RxMode** → **DUAL RX RESPOND** also watches the second VFO.

### Find activity with the spectrum analyzer

1. In VFO mode, tune to the middle of the band: **156.500** for marine, **125.000** for airband, **462.6375** for FRS.
2. Press **F + 5**. Busy frequencies show as spikes.
3. **▲ / ▼** move along the band; **1 / 7** widen or narrow the view.
4. **PTT** opens the detail monitor on the last signal heard (it doesn't transmit). **EXIT** goes back.
5. Found something worth keeping? Note the frequency, leave the spectrum, tune it in VFO mode and save it (**MENU → ChSave**).

The full key list is in [04 · F4HWN spectrum keys](04-custom-firmware.md#f4hwn-spectrum-keys).

### Use the apps

**F + 7** opens the launcher. Some places to try them:

| Where | App | What you'll see |
|-------|-----|-----------------|
| The seawall or Canada Place | **AIS RX** | Ship names and positions, so you can tell who's talking on Ch 12 |
| Near YVR | **ACARS RX** | Text messages from aircraft; tune 131.550 MHz AM first |
| Anywhere | **Broadcast FM** | FM radio, with station scan and presets |
| Anywhere, after a balloon launch | **Sonde** | Radiosonde position and data; **GeoNav** then points you to it |
| Anywhere | **AF Spectro** | What the audio you're hearing looks like |

Each app's keys and screens are explained in [15 · F4HWN Fusion Apps](15-apps.md).

### Listen to specific services

- **Airband:** AM, the CFG 2 (Harbour) or CFG 4 (Airports) profile. Tips in [06](06-airband.md).
- **Marine:** FM, Ch 16 and Ch 12 first. Weather on the WX channels. See [07](07-marine-vhf.md).
- **FRS walkie-talkies:** listen with [frs.csv](chirp/frs.csv). Read [the caveats](11-frequency-reference.md#licence-free-frs-462467-mhz) before transmitting.
- **Ham radio:** once licensed, set F Lock to **CA HAM** and see [09](09-ham-radio.md) for repeaters and your first contact.

### Keep it healthy

- **Before any firmware update**, save every profile with CHIRP and make a fresh external-flash backup. Then follow the new release's notes; [Upgrading F4HWN Fusion from v7 to v8](04-custom-firmware.md#upgrading-f4hwn-fusion-from-v7-to-v8-v3--uv-k1) shows what that usually involves.
- **Never upload a CHIRP image saved under a different firmware version.** Download fresh, then paste channels in.
- **Something wrong?** See [12 · Troubleshooting](12-troubleshooting.md). UV Studio's **Factory reset** view can put the stock Quansheng firmware back; it erases everything F4HWN stored.

## Sources

- F4HWN for UV-K1 / UV-K5 V3: [v8.0.0 release notes](https://github.com/armel/uv-k1-k5v3-firmware-custom/releases/tag/v8.0.0) and [README](https://github.com/armel/uv-k1-k5v3-firmware-custom)
- F4HWN wiki: [Getting started](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Getting-started), [UV Studio](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/UV-Studio), [Menu](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Menu), [Overlay apps](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Overlay-apps), [Multiboot and Multiconfig](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Multiboot-and-Multiconfig)
