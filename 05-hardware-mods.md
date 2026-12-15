# 05 · Hardware Mods

Mods are listed from **easiest/safest** to **hardest/riskiest**. Do the easy ones first.

> 🔧 Anything that involves opening the radio voids the warranty and can damage it. Practise soldering on scrap boards first. Have ESD protection (a wrist strap) and a fine-tip iron.

---

## Level 1: no tools

### 1. Better antenna ⭐ (biggest improvement)
The stock rubber-duck antenna is a compromise. Upgrades:
- **Longer dual-band whip** (e.g. Nagoya NA-771 style, ~40 cm) for 2 m/70 cm and marine.
- **Airband-specific antenna**, or a telescopic whip set to ~56 cm for 118–137 MHz.
- **External antenna** via an SMA-to-BNC/SO-239 adapter for a roof/attic antenna.
- Check the **SMA gender** (radio is usually SMA-female, so the antenna must be SMA-male).

See [10 · Accessories & Antennas](10-accessories-antennas.md).

### 2. Custom firmware
Not "hardware", but it's the biggest functional upgrade. See [04](04-custom-firmware.md).

### 3. USB-C battery / larger battery
Higher-capacity UV-K5 packs (some with built-in USB-C charging) give longer listening sessions.

### 4. Earpiece / speaker-mic
Any **Kenwood 2-pin** accessory works. Good for listening quietly at airports or marinas.

---

## Level 2: open the case, minimal soldering

### Opening the radio
1. Remove the battery and antenna.
2. Remove the antenna-nut ring and the volume knob.
3. Remove the screws on the back of the chassis.
4. Gently lever the chassis out of the front shell from the bottom. **Watch the ribbon/flex for the speaker and keypad.**

### 5. EEPROM upgrade (8 KB → 128 KB–512 KB)
- **Why:** some firmwares (e.g. **losehu**, some **IJV** builds) need a larger EEPROM for more channels, bigger features or the Si4732 mod.
- **What:** replace the 8-pin SOIC EEPROM (BL24C64 or similar) with a larger I²C EEPROM (e.g. **M24M02**, 24C512 family). Check what your chosen firmware supports.
- **How:**
  1. **Back up the full EEPROM** first (calibration!).
  2. Desolder the old chip (hot air is easiest; or flood both sides with low-melt solder).
  3. Solder in the new chip; check the pin-1 orientation.
  4. Flash firmware that supports the larger EEPROM, then **restore calibration** into the correct location for that firmware.
- **Difficulty:** ⭐⭐ (SOIC-8 soldering).

### 6. Backlight / LCD tweaks
Some people change backlight resistors or swap the LCD for better contrast. Cosmetic; optional.

---

## Level 3: serious mods

### 7. Si4732 shortwave/HF receiver mod ⭐ (for real shortwave)
- **What:** adds a **Silicon Labs Si4732** receiver chip (the same family used in popular pocket SW receivers like the ATS-20/ATS-25) wired to the UV-K5's I²C bus and audio path.
- **What you gain:**
  - Proper **AM shortwave** (≈ 1.8–30 MHz) and **LW/MW** reception.
  - Real **SSB** (with SSB patch support in firmware) for listening to ham HF, maritime HF, HFDL voice/aviation HF.
  - Much better sensitivity and selectivity than the BK4819 on HF.
- **Needs:**
  - Si4732 chip (or module), a 32.768 kHz crystal, a few passives, fine enamelled wire.
  - Usually the **EEPROM upgrade** too.
  - A firmware that supports it (e.g. **losehu**, some **F4HWN/IJV** variants. Check current support).
- **Difficulty:** ⭐⭐⭐⭐ (SSOP soldering, fine wiring, RF switching). Follow a published step-by-step guide with photos; don't improvise.
- **Alternative:** buy a separate **Si4732 receiver** (ATS-25 class) or an **SDR**. That's often cheaper in time and risk. See [08](08-shortwave.md).

### 8. RF front-end / filter mods
The community has published capacitor/filter changes to:
- improve sensitivity in particular ranges (e.g. HF or airband), or
- improve TX harmonic filtering.
These are **board-revision specific**. Follow only guides written for your exact PCB revision, and measure before and after (NanoVNA / tinySA) if you can.

---

## Mod tracking

Keep a log in this repo so you know what's been done to the radio:

| Date | Mod | Parts | Notes / results |
|------|-----|-------|-----------------|
| YYYY-MM-DD | Antenna → NA-771 | | |
| YYYY-MM-DD | Firmware → F4HWN vX.Y | | Calibration backed up: `backups/…` |
