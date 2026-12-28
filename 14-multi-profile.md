# 14 · Multi-Profile Setup (Multiconfig)

F4HWN Fusion (v7 and v8) can hold **five separate radio setups** and switch between them from the menu, with no computer. Each setup, called a *configuration bank*, has its own channels, scan lists and settings. You might keep one for airband, one for marine and one for ham, and load whichever one you need when you go out.

This chapter explains how banks work and how to program them. For a worked Vancouver example with ready-made channel files, see the separate [Vancouver Monitoring & Scanning](vancouver-monitoring.md) document.

## What you need

| Requirement | Why |
|---|---|
| **UV-K5 V3 or UV-K1** (PY32F071 chip) | Multiconfig lives in the radio's larger external flash. The original UV-K5 (DP32G030) can't run this firmware. See [04](04-custom-firmware.md#step-0-identify-your-hardware) to identify yours. |
| **F4HWN Fusion v8** (or v7) from [armel/uv-k1-k5v3-firmware-custom][fw] | From v8.0.0, Fusion is the only edition. The UV-K5 V1 builds of F4HWN don't have Multiconfig. Upgrading from v7: see [04](04-custom-firmware.md#upgrading-f4hwn-fusion-from-v7-to-v8-v3--uv-k1). |
| **CHIRP with the F4HWN driver from the same release** (`f4hwn.chirp.k1-k5v3.v8.0.0.py` for v8.0.0) | The built-in UV-K5 driver opens F4HWN radios read-only. See [03](03-programming-chirp.md). |
| **[UV Studio][uvstudio]** in Chrome or Edge (optional) | For a full backup of every bank before you start. |

To check, open **MENU → SysInf**. The first page shows the firmware version and edition, and **SLOT** and **CFG** badges: the running firmware slot and configuration bank (`M` means Main).

## How banks work

There are five banks: **CFG M** (Main) and **CFG 1** to **CFG 4**.

| Stored separately in each bank | Shared by all banks |
|---|---|
| Memory channels and their names | Calibration |
| Up to 24 named scan lists | Boot logo |
| VFO A/B frequencies and watch mode | Overlay apps |
| Priority channels | Multiboot firmware slots |
| Radio settings: squelch, scan resume, display mode, etc. | |

The status bar shows which bank is active (**CM** or **C1** to **C4**), and so does **SysInf**.

Banks are linked to **Multiboot** firmware slots: by default, firmware slot N uses CFG N and the Main slot uses CFG M. SetCfg overrides that link, and the override survives power-off. If you boot a different firmware slot from the Multiboot menu, the default link is restored. If you only ever run one firmware, you can ignore this.

## Plan your profiles first

Write down what each bank is for before you program anything. Some ways to split them:

- **By place:** home, harbour, airport, a ferry trip.
- **By activity:** airband, marine, ham, everything.
- **By who uses it:** a locked-down listen-only bank for someone else, a ham bank for you.

Two tips:

- Keep **CFG M** as the bank you use most. It's where the radio starts after a firmware update or a Multiboot change.
- Keep **one bank with everything** (for example your full channel list) for when you don't know what you'll want.

## Switch banks on the radio

1. Press **MENU** and go to the **Channels** category.
2. Choose **SetCfg** and press **MENU**.
3. Pick **M**, **1**, **2**, **3** or **4** and press **MENU**.
4. At **SURE?** press **MENU** again.

The radio stops any scan, loads the bank and returns to the main screen. It doesn't restart. Choosing the bank you're already on does nothing. If you see **CFG ERROR**, the radio couldn't record the change; try again.

## Program each bank with CHIRP

**First, back up everything.** In UV Studio, make a **full external flash backup**. It holds all five banks, the firmware slots, apps and calibration, so it can undo any mistake below. Also keep your separate calibration backup from [04](04-custom-firmware.md#step-1-back-up-calibration).

The F4HWN CHIRP driver doesn't know about banks. It reads and writes **the bank that is active on the radio**, so you program one bank at a time:

1. On the radio, switch to the bank you want to program (MENU → SetCfg).
2. In CHIRP, load the F4HWN module (File → Load Module; needs Help → Developer Mode), then **Radio → Download from radio**. Choose **Quansheng** and **UV-K1 & UV-K5 V3 (F4HWN)**.
3. **Save the download as its own file**, named after the bank, e.g. `cfg-2-harbour.img`. This is your backup of that bank.
4. Paste in the bank's channels (see [CSV templates](03-programming-chirp.md#csv-templates)), set scan lists and settings as described below, and **Radio → Upload to radio**.
5. Repeat for the next bank.

> ⚠️ **Check this the first time.** The F4HWN docs don't say how CHIRP treats banks. After you upload to one bank, switch to another bank on the radio and make sure its channels haven't changed. If they have, restore from your UV Studio backup.

Don't upload one bank's `.img` while a different bank is active, or you'll overwrite it.

## Copy a bank to a second radio

A bank's `.img` can go to another radio, if both run the **same firmware version** and you use the same driver. The driver writes the channels and settings (memory 0x0000–0xA1A0) but not the calibration (from 0xB000), unless you tick **Upload Calibration**.

1. On the second radio, switch to the same bank (**MENU → SetCfg**).
2. In CHIRP, download from the second radio and save it, as a backup.
3. **File → Open** the first radio's image for that bank, e.g. `cfg-2-harbour.img`.
4. Check **Settings → Calibration → Upload Calibration** is **unticked**. Each radio's calibration is unique, and uploading another radio's would spoil its power and receive readings.
5. **Radio → Upload To Radio**, choosing the second radio's port.
6. Fix anything that should differ between the radios. The image carries every setting, including **F Lock** and **MyCall**: set those to suit whoever uses the second radio.

Repeat for each bank. Without a computer, the **AirCopy** app does the same job between two radios and keeps each one's calibration ([15 · AirCopy](15-apps.md#aircopy)); over the air it transmits on 434.5 MHz, so it needs a ham licence.

## Scan lists inside a bank

Each bank has its own **24 scan lists**. Scan lists matter more here than on stock firmware, because they let one bank cover several groups of channels without scanning all of them at once.

**The rules:**

- Each channel is in **one** list (01–24), in **ALL** lists, or **OFF** (never scanned). The firmware stores a single list number per channel, so it can't be in two specific lists. Ways round it:
  - Set it to **ALL** if you want it in every scan (good for Ch 16).
  - Scan the lists together with **MIX** (below).
  - Program the frequency **twice**, in two memories, one in each list. It costs a memory, but each bank has 1024.
- List names can be up to 4 characters in CHIRP, but the radio shows 3 in places. **Use 3-character names** like `MAR`, `AIR` or `HAM`.
- **MIX** scans a set of lists you choose, as if they were one list.

**In CHIRP:**

- **View → Show Extra Fields** shows a **Scanlists** column for each channel. Set it there.
- **Settings → Scan Lists** holds the list names (**Scan List Name 1–24**, 3 characters each), the default list to scan (**Default Scan Lists (ScList)**), and the priority channels. The MIX selection is under **Settings → Mixed Scan Lists**.
- **CSV files can't carry scan list assignments.** They're lost on paste, so set the Scanlists column after pasting. The CSV files in this repo note the intended list in each row's comment, e.g. `[L1 MAR]`.

**On the radio:**

| To | Do this |
|---|---|
| Put a channel in a list | Select the channel in memory mode and **long-press 5**. Each press cycles OFF → 1 … 24 → ALL. Or use the **ScList** menu |
| Choose which list to scan | **ScList** menu (Scan category): a list, **ALL** or **MIX** |
| Set up MIX | ScList → **MIX** → **MENU**, toggle lists with **MENU**, **EXIT** to save. At least one list must stay on |
| Start a memory scan | In memory mode (**F + 3**), **long-press \*** |
| Change list while scanning | **Long-press \*** for the next list, **F + ▲/▼** to browse, or type **01**–**24** for a list, **25** for MIX, **00** for ALL |
| Reverse direction | **▲/▼** while scanning |
| Skip a busy channel until power-off | While stopped on it, **long-press MENU** |
| Stop | **EXIT** goes back to where you started. **PTT** or **MENU** stays on the active channel |

## Other settings to check in each bank

These are stored per bank, so set them in every bank you use:

| Menu | Suggested | What it does |
|---|---|---|
| **ChDisp** | NAME + FREQ | Show channel names (see [02](02-basic-operation.md)) |
| **ScnRev** | CARRIER, 2–3 s | Waits 2–3 s after a signal ends before moving on, so you hear the reply. **STOP** stays put; **TIMEOUT** moves on after a fixed time |
| **SQL** | 2–3; 1 for distant airband | Squelch |
| **ScPri**, **PriCh1**, **PriCh2** | On; Ch 16 or a tower | Checks up to two priority channels during a scan |
| **RxMode** | DUAL RX RESPOND or FULL RX RESPOND | Watch both VFOs (and the priority channels in FULL modes) |
| **ScList** | The bank's main list | Which list a scan starts with |

**Transmit protection.** The surest way to stay listen-only is **F Lock**, which sets which bands the radio will transmit on at all. Turn the radio on while holding **PTT + side button 1** to reach the hidden menu, then set **F Lock** to **DISABLE ALL** (no transmit anywhere) or **CA HAM** (Canadian ham bands only, if you're licensed). Per-channel **TXLock** then keeps each channel inside that plan. Check F Lock after switching banks the first time, since the docs don't say whether it's shared.

## Sources

- [F4HWN for UV-K1 / UV-K5 V3: README and releases][fw]
- F4HWN wiki: [Multiboot and Multiconfig][wiki-mc], [Menu][wiki-menu], [Scanning][wiki-scan], [Button functions][wiki-keys], [Programming with CHIRP][wiki-chirp]
- [UV Studio][uvstudio] and its [wiki page][wiki-uvs]

[fw]: https://github.com/armel/uv-k1-k5v3-firmware-custom
[uvstudio]: https://armel.github.io/uvstudio/
[wiki-mc]: https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Multiboot-and-Multiconfig
[wiki-menu]: https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Menu
[wiki-scan]: https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Scanning
[wiki-keys]: https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Button-functions
[wiki-chirp]: https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/Programming-with-CHIRP
[wiki-uvs]: https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/UV-Studio
