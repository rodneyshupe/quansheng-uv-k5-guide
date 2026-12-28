# 02 · Basic Operation (Stock Firmware)

> Custom firmwares change many of these key bindings. This page covers **stock Quansheng firmware**. Learn it first so you know the basics, then see [04](04-custom-firmware.md).

## Key concepts

| Term | Meaning |
|------|---------|
| **VFO mode** | "Dial mode": type in any frequency directly. Best for exploring. |
| **MR mode** (Memory) | Stored channels. Best for everyday use. |
| **A / B** | Two independent receivers (top and bottom lines on the display). Only one transmits. |
| **Dual Watch** | Alternates listening between A and B. |
| **Squelch (SQL)** | Mutes the speaker until a signal is strong enough. Higher = quieter, but weak signals are missed. |
| **Step** | How far the frequency moves each time you press ▲/▼. |
| **CTCSS / DCS** | Sub-audible tones/codes. Repeaters often need a TX tone to open. |
| **Offset / Shift** | Repeaters listen on one frequency and transmit on another. |
| **W/N** | Wide (25 kHz) or Narrow (12.5 kHz) bandwidth. |

## The F (function) key

Press **F** (the `#` key on most units), then a number:

| Key | Function |
|-----|----------|
| F + 1 | **BAND**: jump between frequency bands |
| F + 2 | **A/B**: switch between the A and B receivers |
| F + 3 | **VFO/MR**: toggle frequency mode / memory mode |
| F + 4 | **FC**: frequency counter / copy from a nearby radio |
| F + 5 | **NOAA** weather scan (US versions); **spectrum** on most custom firmware |
| F + 6 | **H/M/L**: TX power |
| F + 7 | **VOX** on/off |
| F + 8 | **R**: reverse (listen on the repeater input) |
| F + 9 | **CALL**: call channel |
| F + 0 | **FM** broadcast radio |
| F + * | Scan for CTCSS/DCS tones |
| Long-press # | Keypad lock |
| * (SCAN) | Start/stop scanning |

## Entering a frequency (VFO mode)

1. Switch to VFO mode with **F + 3** if needed.
2. Type the frequency digits: e.g. `1 4 6 5 2 0` for 146.520 MHz.
3. The radio fills in the rest when you finish typing. Press **EXIT** to cancel.

## The menu

Press **MENU**, scroll with **▲/▼**, press **MENU** to edit, change with **▲/▼**, then **MENU** to save or **EXIT** to cancel.

Settings you'll use first:

| Menu | What to set |
|------|-------------|
| **Sql** | Squelch level 0–9. Start at **3–4**. |
| **Step** | 25 kHz for marine; **8.33 or 25 kHz** for airband (depends on region); 12.5 or 5 kHz for ham. |
| **TxPwr** | Power level. Use the lowest that works. |
| **W/N** | Bandwidth. Narrow for most modern business/ham; wide for marine and airband. |
| **Demodu** (Demodulation) | **AM** for airband; **FM** for marine/ham/weather. |
| **T-CTCS / T-DCS** | Tone sent when you transmit (repeater access). |
| **R-CTCS / R-DCS** | Tone needed to open your squelch. Leave **OFF** while listening and exploring. |
| **TxODir / TxOffs** | Repeater shift direction (+/−) and amount (0.600 MHz on 2 m, 5.000 MHz on 70 cm in North America). |
| **BusyCL** | Busy-channel lockout: prevents transmitting over someone. Turn **ON**. |
| **MDF** (**ChDisp** on F4HWN) | What memory mode shows: frequency, channel number, name, or **name + frequency** (recommended). Names only show in memory mode (**F + 3** toggles VFO/MR). |
| **ChSave** | Saves the current VFO settings to a memory channel. |
| **ChDele** | Deletes a memory channel. |
| **Beep** / **Roger** | Key beeps and end-of-transmission tones. |
| **BatSav** | Battery saver. On saves power, but may miss the start of transmissions. |
| **Backlight** / **BLTime** | Display backlight timeout. |
| **Reset** | Factory reset. Be careful. |

## Saving a channel (on the radio)

1. In VFO mode, set the frequency, Demodu, W/N, step and tones.
2. **MENU** → **ChSave** → pick a channel number → **MENU** to save.
3. (Optional) **MENU** → **ChName** to give it a name.

> Typing channels in by hand is slow. Use CHIRP for anything more than a few ([03](03-programming-chirp.md)).

## Factory channels

The radio ships with 17 memories filled in, named **CH001**–**CH017**. They are filler channels, not a useful channel plan: they climb in 1 MHz steps across 70 cm (CH001–CH011) and in 500 kHz steps across 2 m (CH012–CH017). Every one of them falls inside an amateur band, so you need an amateur licence to transmit on any of them. Several also land in segments where simplex FM doesn't belong.

All 17 are set up the same way: FM (wide), simplex, high power (5 W), 6.25 kHz step, and **tone squelch (TSQL) with a different CTCSS tone on each**. Tone squelch keeps the speaker quiet unless a signal carries that exact tone, so on these channels you won't hear ordinary untoned traffic. Set **R-CTCS** (and **T-CTCS**) to OFF on a channel if you want to hear everything on it.

| Ch    | Frequency (MHz) | CTCSS (Hz) | Band  | Where it sits in the band plan | Notes |
|-------|-----------------|------------|-------|--------------------------------|-------|
| CH001 | 430.025 | 100.0 | 70 cm | Bottom of the Canadian 70 cm band (430–450 MHz) | Below 430 MHz isn't amateur in Canada (the US band starts at 420) |
| CH002 | 431.025 | 103.5 | 70 cm | Lower 70 cm | Use varies by regional band plan |
| CH003 | 432.025 | 136.5 | 70 cm | Weak-signal segment (432.000–432.100 MHz, CW/EME) | Not an FM channel; leave it for CW and SSB operators |
| CH004 | 433.025 | 141.3 | 70 cm | Mid 70 cm | Use varies by regional band plan |
| CH005 | 434.025 | 151.4 | 70 cm | Mid 70 cm, just below the satellite sub-band | Use varies by regional band plan |
| CH006 | 435.025 | 162.2 | 70 cm | Amateur-satellite sub-band (435–438 MHz) | Receive only; satellite downlinks need Doppler tuning |
| CH007 | 436.025 | 171.3 | 70 cm | Amateur-satellite sub-band (435–438 MHz) | Receive only; satellite downlinks need Doppler tuning |
| CH008 | 437.025 | 183.5 | 70 cm | Amateur-satellite sub-band (435–438 MHz) | Receive only; satellite downlinks need Doppler tuning |
| CH009 | 438.025 | 192.8 | 70 cm | Upper 70 cm | ATV, links or repeaters, depending on the region |
| CH010 | 439.025 | 203.5 | 70 cm | Upper 70 cm | ATV, links or repeaters, depending on the region |
| CH011 | 440.025 | 225.7 | 70 cm | Repeater segment (440–450 MHz) | Probably a repeater input or output; don't transmit on it simplex |
| CH012 | 144.025 | 67.0 | 2 m   | CW / EME weak-signal segment (144.000–144.100 MHz) | Not an FM channel |
| CH013 | 144.525 | 71.9 | 2 m   | Repeater-input and linear-translator area in North American plans | Probably a repeater input |
| CH014 | 145.025 | 77.0 | 2 m   | Simplex and packet area (about 145.0–145.1 MHz) | You may hear digital (packet) bursts |
| CH015 | 145.525 | 82.5 | 2 m   | Upper 145 MHz | Simplex in many regional plans |
| CH016 | 146.025 | 88.5 | 2 m   | Repeater-input segment (146.01–146.37 MHz in North America) | Probably a repeater input |
| CH017 | 146.525 | 94.8 | 2 m   | 5 kHz above 146.520 MHz, the national FM simplex calling frequency | Off-channel; use 146.520 MHz instead ([11](11-frequency-reference.md#quick-table)) |

Segment boundaries differ between band plans. Check the [Radio Amateurs of Canada band plans](https://www.rac.ca/) (or your national society's) before you put any of these channels to use. Most people overwrite all 17 memories when they first program the radio. To put them back with CHIRP, use [chirp/default-channels.csv](chirp/default-channels.csv). It also restores the factory power, 5 W.

## Scanning

- **VFO scan:** in VFO mode press **\*** to scan up from the current frequency by the step size.
- **Memory scan:** in MR mode press **\*** to scan the channels in the scan list.
- **Scan lists:** each memory can be in *ScAdd1* or *ScAdd2*. Switch lists with long-press **\*** (varies by firmware version).
- Press **\*** or **EXIT** to stop.

> Custom firmware adds **spectrum scanning**, a live graph of a band showing where signals are. It's much faster than step-scanning. See [04](04-custom-firmware.md).

## Charging & power

- Use the drop-in desk charger or (on many battery packs) **USB-C** directly on the battery.
- Long-press the **power/volume knob** to turn on/off; turn it to set volume.
- The flashlight button is on the side (side key 1 on most units) or set by menu.

## First things to try

1. **Weather radio** (US NOAA; in Canada, Coast Guard marine weather on the coast): F + 5, or tune 162.400–162.550 MHz FM. Weatheradio Canada shut down in March 2026.
2. **FM broadcast**: F + 0.
3. **Airband**: tune your local ATIS or tower frequency in **AM** ([06](06-airband.md)).
4. **2 m ham calling frequency**: 146.520 MHz FM (US). Listen only until you're licensed.
