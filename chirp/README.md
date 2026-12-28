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

The two `.img` files in this folder are CHIRP images of a complete radio, settings included, not channel lists. Only upload an image to the radio it came from, or you'll overwrite that radio's settings.

### default-channels.csv

Use it to put the factory channels back after you've overwritten them. All 17 are FM (wide), simplex, no tones, 25 kHz step. The names are blank; each comment gives the factory channel number (M001–M017) and where it sits in the band plan. All of them are in amateur bands, so you need a licence to transmit on them.

### frs.csv

All 22 FRS channels, named `FRS 1` to `FRS 22`, in channel order: memory number = FRS channel number. They're NFM (12.5 kHz), simplex, no tones, 12.5 kHz step. The comments on channels 8–14 note their 0.5 W limit.

The UV-K5 isn't certified for FRS, so transmitting on these channels with it isn't strictly legal; read the caveats in [chapter 11](../11-frequency-reference.md#licence-free-frs-462467-mhz) first. The file doesn't set power, so pick a low setting after you paste the rows in. To talk to an FRS radio that uses a "privacy code", set the matching CTCSS or DCS tone.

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

Every file has the same 14 columns, a subset of CHIRP's generic CSV format:

| Column | What it holds |
|--------|---------------|
| Location | Memory number on the radio |
| Name | Channel name, up to 10 characters on F4HWN |
| Frequency | Receive frequency in MHz |
| Duplex / Offset | Repeater shift (`+`, `-` or blank for simplex) and its size in MHz |
| Tone | Tone mode: blank (none), `Tone`, `TSQL` or `DTCS` |
| rToneFreq / cToneFreq | CTCSS tone in Hz for transmit and for squelch. `88.5` is CHIRP's placeholder when Tone is blank |
| DtcsCode / DtcsPolarity | DCS code and polarity. `023` / `NN` are placeholders when Tone is blank |
| Mode | `FM` (wide, 25 kHz), `NFM` (narrow, 12.5 kHz) or `AM` |
| TStep | Tuning step in kHz |
| Skip | `S` marks a channel to skip when scanning (the `[skip]` broadcasts); otherwise blank. Not every driver uses it, so still set those channels' scan list to OFF |
| Comment | Notes; shown only in CHIRP, not on the radio |

None of the files set transmit power. Choose it in CHIRP after you paste the rows in.

## Loading a file

1. In CHIRP, download from the radio first (`Radio → Download From Radio`) and save that image as your backup.
2. Open the CSV with `File → Open`. It opens in its own tab.
3. Select the rows you want, copy them, and paste them into the radio's tab at the memory where they should start.
4. Fix anything the CSV can't carry: power, and scan lists for the profile files.
5. Upload with `Radio → Upload To Radio`.

Pasting replaces whatever is in those memories, so check the Memories column above for clashes with channels you want to keep.
