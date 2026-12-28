# CHIRP channel files

These are channel lists for the Quansheng UV-K5 and UV-K1, ready to load into [CHIRP](https://chirpmyradio.com). They were made for the F4HWN firmware but use only standard CHIRP columns, so they also work with stock firmware and other drivers. How to use CHIRP is covered in [03 · Programming with CHIRP](../03-programming-chirp.md).

## The files

| File | Channels | Memories | What it is | Described in |
|------|---------:|----------|------------|--------------|
| [default-channels.csv](default-channels.csv) | 17 | 1–17 | The factory channels the radio ships with (70 cm and 2 m filler) | [02 · Factory channels](../02-basic-operation.md#factory-channels) |
| [frs.csv](frs.csv) | 22 | 201–222 | The 22 FRS/GMRS channels, NFM | [11 · Licence-free: FRS](../11-frequency-reference.md#licence-free-frs-462467-mhz) |
| [profiles/cfg-m-vancouver_bc_full.csv](profiles/cfg-m-vancouver_bc_full.csv) | 135 | 4–222 | Everything for Vancouver: marine, weather, ham, airband, FRS. Also works on its own | [Vancouver Monitoring: CFG M](../vancouver-monitoring.md#cfg-m-everything), [11 · CHIRP channel file](../11-frequency-reference.md#chirp-channel-file) |
| [profiles/cfg-1-false-creek.csv](profiles/cfg-1-false-creek.csv) | 35 | 6–222 | False Creek ferries and marinas, plus FRS | [Vancouver Monitoring: CFG 1](../vancouver-monitoring.md#cfg-1-false-creek-ferries-and-marinas) |
| [profiles/cfg-2-harbour.csv](profiles/cfg-2-harbour.csv) | 41 | 6–222 | Vancouver Harbour: floatplanes, heliport, SeaBus, FRS | [Vancouver Monitoring: CFG 2](../vancouver-monitoring.md#cfg-2-vancouver-harbour) |
| [profiles/cfg-3-bc-ferries.csv](profiles/cfg-3-bc-ferries.csv) | 18 | 6–188 | BC Ferries terminals and the Strait | [Vancouver Monitoring: CFG 3](../vancouver-monitoring.md#cfg-3-bc-ferries) |
| [profiles/cfg-4-airports.csv](profiles/cfg-4-airports.csv) | 40 | 121–167 | Airports: YVR tower and approach, Boundary Bay, Pitt Meadows, Langley, Abbotsford, Vancouver Harbour (AM) | [Vancouver Monitoring: CFG 4](../vancouver-monitoring.md#cfg-4-airports) |

The `profiles/` files are meant to go in separate F4HWN configuration banks, one file per bank, numbered to match: `cfg-m-…` goes in CFG M, `cfg-1-…` in CFG 1, and so on.

Every file uses the same memory numbers: a frequency has one number wherever it appears. `default-channels.csv` keeps the factory numbers 1–17. None of its frequencies are in another file, but loading it into a profile overwrites marine memories 4–17. Marine channels sit at their channel number (Ch 16 is memory 16), weather at 91–95, ham at 101–117, airband at 121–167, BC Ferries' business channels at 181–188, and FRS above everything: FRS channel *n* is memory 200 + *n* (201–222). `cfg-m-vancouver_bc_full.csv` holds every channel except the BC Ferries business ones. See [14 · Multi-Profile Setup](../14-multi-profile.md).

The two `f4hwn.chirp.k1-k5v3.*.py` files are the F4HWN CHIRP drivers for V3 / UV-K1 radios, v7.0.0 and v8.0.0 (load one with `File → Load Module`). Use the one that matches the firmware on your radio. They keep their own GPL licence.

The two `.img` files in this folder are CHIRP images of a complete radio, settings included, not channel lists. You can upload an image to another radio, as long as it runs the same firmware version and has the same bank active: see [14 · Copy a bank to a second radio](../14-multi-profile.md#copy-a-bank-to-a-second-radio). Leave **Settings → Calibration → Upload Calibration** unticked, so the other radio keeps its own calibration. Uploading replaces all that bank's channels and settings.

### default-channels.csv

Use it to put the factory channels back after you've overwritten them. The settings come from a CHIRP download of a factory-fresh radio: names `CH001`–`CH017`, FM (wide), simplex, 6.25 kHz step, and tone squelch (TSQL) with a different CTCSS tone on each channel. Each comment says where the channel sits in the band plan. Power is the factory 5 W. All of them are in amateur bands, so you need a licence to transmit on them.

### frs.csv

All 22 FRS channels, named `FRS 1` to `FRS 22`, in channel order at memories 201–222 (memory = 200 + FRS channel), the same numbers the profiles use. They're NFM (12.5 kHz), simplex, no tones, 12.5 kHz step. The comments on channels 8–14 note their 0.5 W limit.

The UV-K5 isn't certified for FRS, so transmitting on these channels with it isn't strictly legal; read the caveats in [chapter 11](../11-frequency-reference.md#licence-free-frs-462467-mhz) first. The file sets 0.5 W. To talk to an FRS radio that uses a "privacy code", set the matching CTCSS or DCS tone.

### profiles/cfg-m-vancouver_bc_full.csv

The full list for downtown Vancouver, used as the CFG M profile. It loads into a radio without profiles too. Memory numbers are grouped by service:

| Memories | Contents |
|----------|----------|
| 1–88 | Marine. Memory number = channel number (4 = 04A, 21 = 21B, 22 = 22A, 83 = 83A) |
| 91–95 | Weather and Coast Guard marine broadcasts |
| 101–117 | Ham repeaters, simplex, APRS, ISS, SO-50 |
| 121–167 | Airband (AM) |
| 201–222 | FRS 1–22 |

Everything except the ham and FRS channels is receive only; read the FRS caveats before transmitting there.

### profiles/*.csv

Each comment ends in a tag that says which scan list the channel belongs in, for example `[L1 AIR]` or `[L3 FRS]`. CSV files can't carry scan lists, so set CHIRP's **Scanlists** column from the tag after you paste the rows in. Channels tagged `[skip]` are continuous broadcasts (ATIS, marine weather): set their scan list to OFF. [Vancouver Monitoring & Scanning](../vancouver-monitoring.md#the-five-profiles) lists the scan lists for each bank.

## Columns

Every file uses CHIRP's full generic CSV format: the same 21 columns CHIRP writes when you export a radio to CSV.

| Column | What it holds |
|--------|---------------|
| Location | Memory number on the radio |
| Name | Channel name, up to 10 characters on F4HWN |
| Frequency | Receive frequency in MHz |
| Duplex / Offset | Repeater shift (`+`, `-` or blank for simplex) and its size in MHz |
| Tone | Tone mode: blank (none), `Tone` (transmit tone only), `TSQL` (tone squelch, using cToneFreq both ways) or `DTCS` |
| rToneFreq / cToneFreq | CTCSS tone in Hz: rToneFreq for `Tone` mode, cToneFreq for `TSQL`. `88.5` is CHIRP's placeholder when the tone isn't used |
| DtcsCode / DtcsPolarity / RxDtcsCode | DCS transmit code, polarity and receive code. `023` / `NN` / `023` are placeholders when DCS isn't used |
| CrossMode | Tone combination for `Cross` tone mode. `Tone->Tone` is the placeholder |
| Mode | `FM` (wide, 25 kHz), `NFM` (narrow, 12.5 kHz) or `AM` |
| TStep | Tuning step in kHz |
| Skip | `S` marks a channel to skip when scanning (the `[skip]` broadcasts); otherwise blank. Not every driver uses it, so still set those channels' scan list to OFF |
| Power | Transmit power, e.g. `0.5W`. CHIRP should match it to the nearest level the radio has (see below) |
| Comment | Notes; shown only in CHIRP, not on the radio |
| URCALL / RPT1CALL / RPT2CALL / DVCODE | D-STAR digital voice fields. Always blank: the UV-K5 has no D-STAR |

Power is set like this:

| Channels | Power | Why |
|----------|-------|-----|
| Factory channels | 5.0 W | What the radio ships with |
| Ham repeaters and simplex (cfg-m-vancouver_bc_full.csv 101–113) | 2.0 W | Enough for the local repeaters; raise it if you can't get in |
| FRS | 0.5 W | The lowest FRS limit |
| Everything else (receive only) | 0.5 W | Keeps power low if you transmit by mistake |

On F4HWN, 0.5 W is **LOW 4** and 2.0 W is **MID**. Check one channel's Power column after pasting, especially with another driver.

## Loading a file

1. In CHIRP, download from the radio first (`Radio → Download From Radio`) and save that image as your backup.
2. Open the CSV with `File → Open`. It opens in its own tab. Row 0 is always empty (CHIRP's CSV format numbers memories from 0); ignore it.
3. Select from the first channel to the last, including the empty rows between them, copy, and paste into the radio's tab at the memory with the same number as the first channel. Pasting fills consecutive memories, so keeping the empty rows keeps every channel at its own number. Check a few afterwards; if they don't line up, paste each run of consecutive rows separately.
4. Fix anything the CSV can't carry: power, and scan lists for the profile files.
5. Upload with `Radio → Upload To Radio`.

Pasting replaces whatever is in those memories, so check the Memories column above for clashes with channels you want to keep.
