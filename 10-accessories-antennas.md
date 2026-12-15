# 10 · Accessories & Antennas

## Must-haves

| Item | Notes | Approx. cost |
|------|-------|-------------|
| **Programming cable** (K-plug, CH340/FTDI/CP2102) | For CHIRP and firmware flashing. Avoid PL2303 clones. | $10–20 |
| **Better antenna** | Biggest improvement for every use case | $15–30 |
| **Spare / higher-capacity battery** | USB-C charging versions are convenient | $15–25 |

## Antennas

> ⚠️ **Check the connector.** The UV-K5's antenna port is usually **SMA-female**, so antennas need **SMA-male**. Look at your radio: if it has a threaded *outer* sleeve with a hole in the middle, it's female.

| Antenna | Best for | Notes |
|---------|----------|-------|
| **Nagoya NA-771 style** (~40 cm whip) | 2 m/70 cm ham, marine | Watch out for fakes; buy from a reputable seller |
| **Diamond SRH77CA / RH77CA** | Ham, marine | Well-made dual-band whip |
| **Abbree / telescopic whip** (~20–110 cm) | **Airband**, exploring | Adjust the length per band (¼ wave ≈ 7125 / f(MHz) cm) |
| **Airband-specific whip** | Airband | Tuned to ~118–137 MHz |
| **Signal Stick** (flexible) | Ham | Durable, good performance |
| **Long wire** (5–10 m) + clip lead | **Shortwave** experiments | Via SMA → BNC adapter |
| **Roof/attic antenna** (discone, dual-band vertical) | Everything, from home | Use good coax (LMR-240/400) and an SMA → SO-239 or BNC adapter |

### Quarter-wave length cheat sheet
| Freq | ¼ λ |
|------|-----|
| 127 MHz (airband) | ~56 cm |
| 146 MHz (2 m) | ~49 cm |
| 157 MHz (marine) | ~45 cm |
| 446 MHz (70 cm) | ~16 cm |

## Nice-to-haves

| Item | Why |
|------|-----|
| **SMA adapters kit** (SMA ↔ BNC, SO-239) | Connect anything |
| **Earpiece / speaker-mic** (Kenwood 2-pin) | Discreet listening at airports/marinas |
| **USB-C battery eliminator** | Run from a power bank or car |
| **FM broadcast band-stop filter** | Stops FM-station overload on airband |
| **Case / belt clip / lanyard** | |
| **NanoVNA** | Measure antennas (SWR) and tune them |
| **tinySA** | Small spectrum analyzer. Check TX harmonics, find signals. |
| **RTL-SDR Blog V4** | A computer-based receiver that complements the UV-K5 (see [08](08-shortwave.md)) |

## Mod parts (if doing [05](05-hardware-mods.md))

- Fine-tip soldering iron, flux, thin solder, solder wick
- Hot-air station (for EEPROM swaps)
- ESD wrist strap
- Kapton tape
- Magnifier / microscope
- Replacement EEPROM (e.g. M24M02 / 24C512): check what the firmware supports
- Si4732 + 32.768 kHz crystal + passives (Si4732 mod)
