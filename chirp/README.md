# CHIRP channel files

These are channel lists for the Quansheng UV-K5 and UV-K1, ready to load into [CHIRP](https://chirpmyradio.com). They were made for the F4HWN firmware but use only standard CHIRP columns, so they also work with stock firmware and other drivers. How to use CHIRP is covered in [03 · Programming with CHIRP](../03-programming-chirp.md).

## The files

| File | Channels | Memories | What it is | Described in |
|------|---------:|----------|------------|--------------|
| [default-channels.csv](default-channels.csv) | 17 | 1–17 | The factory channels the radio ships with (70 cm and 2 m filler) | [02 · Factory channels](../02-basic-operation.md#factory-channels) |
| [frs.csv](frs.csv) | 22 | 1–22 | The 22 FRS/GMRS channels, NFM | [11 · Licence-free: FRS](../11-frequency-reference.md#licence-free-frs-462467-mhz) |
| [vancouver-bc.csv](vancouver-bc.csv) | 99 | 4–153 | Everything for Vancouver: marine, weather, ham, airband | [11 · CHIRP channel file](../11-frequency-reference.md#chirp-channel-file) |
| [profiles/cfg-m-false-creek.csv](profiles/cfg-m-false-creek.csv) | 35 | 1–52 | False Creek ferries and marinas, plus FRS | [Vancouver Monitoring: CFG M](../vancouver-monitoring.md#cfg-m-false-creek-ferries-and-marinas) |
| [profiles/cfg-1-harbour.csv](profiles/cfg-1-harbour.csv) | 41 | 1–62 | Vancouver Harbour: floatplanes, heliport, SeaBus, FRS | [Vancouver Monitoring: CFG 1](../vancouver-monitoring.md#cfg-1-vancouver-harbour) |
| [profiles/cfg-2-bc-ferries.csv](profiles/cfg-2-bc-ferries.csv) | 18 | 1–28 | BC Ferries terminals and the Strait | [Vancouver Monitoring: CFG 2](../vancouver-monitoring.md#cfg-2-bc-ferries) |
| [profiles/cfg-3-yvr.csv](profiles/cfg-3-yvr.csv) | 20 | 1–31 | YVR airport, tower and approach (AM) | [Vancouver Monitoring: CFG 3](../vancouver-monitoring.md#cfg-3-yvr-airport) |

The `profiles/` files are meant to go in separate F4HWN configuration banks, one file per bank. See [14 · Multi-Profile Setup](../14-multi-profile.md).

The two `f4hwn.chirp.k1-k5v3.*.py` files are the F4HWN CHIRP drivers for V3 / UV-K1 radios, v7.0.0 and v8.0.0 (load one with `File → Load Module`). Use the one that matches the firmware on your radio. They keep their own GPL licence.

The two `.img` files in this folder are CHIRP images of a complete radio, settings included, not channel lists. Only upload an image to the radio it came from, or you'll overwrite that radio's settings.

### default-channels.csv

Use it to put the factory channels back after you've overwritten them. The settings come from a CHIRP download of a factory-fresh radio: names `CH001`–`CH017`, FM (wide), simplex, 6.25 kHz step, and tone squelch (TSQL) with a different CTCSS tone on each channel. Each comment says where the channel sits in the band plan. Power is the factory 5 W. All of them are in amateur bands, so you need a licence to transmit on them.

### frs.csv

All 22 FRS channels, named `FRS 1` to `FRS 22`, in channel order: memory number = FRS channel number. They're NFM (12.5 kHz), simplex, no tones, 12.5 kHz step. The comments on channels 8–14 note their 0.5 W limit.

The UV-K5 isn't certified for FRS, so transmitting on these channels with it isn't strictly legal; read the caveats in [chapter 11](../11-frequency-reference.md#licence-free-frs-462467-mhz) first. The file sets 0.5 W. To talk to an FRS radio that uses a "privacy code", set the matching CTCSS or DCS tone.

### vancouver-bc.csv

The full list for downtown Vancouver. Memory numbers are grouped by service:

| Memories | Contents |
|----------|----------|
| 1–88 | Marine. Memory number = channel number (4 = 04A, 21 = 21B, 22 = 22A, 83 = 83A) |
| 91–95 | Weather and Coast Guard marine broadcasts |
| 101–117 | Ham repeaters, simplex, APRS, ISS, SO-50 |
| 121–153 | Airband (AM) |

Everything except the ham channels is receive only.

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
| Ham repeaters and simplex (vancouver-bc.csv 101–113) | 2.0 W | Enough for the local repeaters; raise it if you can't get in |
| FRS | 0.5 W | The lowest FRS limit |
| Everything else (receive only) | 0.5 W | Keeps power low if you transmit by mistake |

On F4HWN, 0.5 W is **LOW 4** and 2.0 W is **MID**. Check one channel's Power column after pasting, especially with another driver.

## Loading a file

1. In CHIRP, download from the radio first (`Radio → Download From Radio`) and save that image as your backup.
2. Open the CSV with `File → Open`. It opens in its own tab.
3. Select the rows you want, copy them, and paste them into the radio's tab at the memory where they should start.
4. Fix anything the CSV can't carry: power, and scan lists for the profile files.
5. Upload with `Radio → Upload To Radio`.

Pasting replaces whatever is in those memories, so check the Memories column above for clashes with channels you want to keep.
