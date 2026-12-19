# 01 · Hardware Overview

## What the UV-K5 is

The Quansheng UV-K5 is a low-cost dual-band (2 m / 70 cm) FM handheld transceiver. It's popular with hobbyists because:

- It **receives far more than it was sold for**: AM airband, marine and weather out of the box, plus much more with custom firmware.
- Its firmware was **reverse-engineered and open-sourced** by the community, which led to many feature-rich alternatives.
- It has **USB-C charging** on most battery packs, a **spectrum display** (with custom firmware) and decent receive performance for the price.

## Inside the radio

| Part | Chip | Notes |
|------|------|-------|
| RF transceiver | **Beken BK4819** | Single-chip radio. Handles FM, AM and (crudely) SSB demodulation. Most of the radio's abilities and limits come from this chip. |
| FM broadcast receiver | **Beken BK1080** | Separate chip for 64–108 MHz broadcast FM (the "FM radio" mode). |
| Microcontroller | **DP32G030** (ARM Cortex-M0) on classic units | 64 KB flash. That small flash is why custom firmwares ship in several feature sets. |
| EEPROM | 8 KB (BL24C64 or similar) | Stores channels, settings and **calibration**. Can be upgraded (see [05](05-hardware-mods.md)). |
| Display | 128×64 monochrome LCD | Backlit |

## Model variants: check yours before flashing

Several radios share the same platform and generally take the same firmware:

- **UV-K5**, **UV-K5(8)**, **UV-K5(99)**: same internals, different labels and batches.
- **UV-K6**: different case and keypad, same platform.
- **UV-5R Plus** (Quansheng-made, not Baofeng): same platform.

> ⚠️ **Newer hardware revisions** (sold in 2025 and later, including some boxes labelled **UV-K5 V3** and the **UV-K1** family) use a **different microcontroller** (PY32F071-class with more flash). Firmware built for the DP32G030 **will not work on them**, and the community has separate builds for them. **Find out which hardware you have before flashing.** See [04 · Custom Firmware](04-custom-firmware.md#step-0-identify-your-hardware).
>
> The label doesn't always say "V3". One UV-K5 V3 made in late 2026 has a battery-bay sticker reading **UV-K6 / UV-K58**, with a small **v3** stamp next to **FCC ID XBPUV-K5**.

## Frequency coverage (approximate)

| Range | Stock firmware | Custom firmware | Notes |
|-------|---------------|-----------------|-------|
| ~18–50 MHz | ✗ | RX (weak) | HF/low VHF. Poor sensitivity: the front end isn't built for it. |
| ~0.1–18 MHz | ✗ | RX (very weak) | Only with some firmwares. Only practical with the Si4732 mod. |
| 64–108 MHz | FM broadcast (BK1080) | ✓ | |
| 108–136 MHz | **RX AM** ✓ | ✓ | **Airband** |
| 136–174 MHz | RX/TX FM | ✓ | 2 m ham, marine, NOAA weather |
| 174–350 MHz | RX | ✓ | 1.25 m ham (222 MHz), military air (225–400, AM) |
| 350–470 MHz | RX, TX 400–470 | ✓ | 70 cm ham, UHF business |
| 470–600 MHz | RX | ✓ | |
| ~600–1300 MHz | ✗ | RX (gaps) | BK4819 has a gap around ~660–840 MHz. Sensitivity falls off at the top. |

Transmit power is roughly **5 W (high) / 2–2.5 W (mid) / ~0.5 W (low)** on 2 m, and a little less on 70 cm. Real output varies from unit to unit.

## What it's good at / not good at

| ✅ Good at | ❌ Not good at |
|-----------|---------------|
| VHF/UHF FM: ham repeaters, simplex | Real HF/shortwave (without the Si4732 mod) |
| AM airband listening | SSB on HF (it works only crudely) |
| Marine and NOAA weather listening | Clean transmit outside 2 m / 70 cm (filtering is designed for those bands only) |
| Quick spectrum view (custom firmware) | Strong-signal environments (it can overload near broadcast towers) |
| Cheap, hackable, fun | Being a certified radio for marine/aviation/GMRS transmitting |

## Physical layout

```
          [ Antenna (SMA) ]
   ┌───────────────────────────┐
PTT│  Side key 1               │  Flashlight (top)
   │  Side key 2               │
   │     ┌─────────────────┐   │
   │     │     DISPLAY     │   │
   │     └─────────────────┘   │
   │  MENU   ▲   ▼   EXIT      │
   │   1     2     3           │
   │   4     5     6           │
   │   7     8     9           │
   │   *     0     #(F)        │
   └───────────────────────────┘
     Speaker/Mic jack (Kenwood 2-pin K-plug)
```

- **Antenna connector:** SMA. Check the gender before buying antennas. The radio side is usually **SMA-female**, so antennas need **SMA-male**. (Baofeng UV-5R is the opposite.)
- **Accessory jack:** Kenwood-style **2-pin K-plug**. It's used for headsets *and* the programming cable.
