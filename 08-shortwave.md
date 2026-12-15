# 08 · Shortwave Listening

## Honest expectations

The UV-K5 is a **VHF/UHF radio**. Its BK4819 chip and front end weren't designed for shortwave (HF, 3–30 MHz).

| Setup | Shortwave result |
|-------|------------------|
| Stock firmware | ❌ No HF coverage |
| Custom firmware (extended range) | ⚠️ Down to ~18 MHz (some firmwares lower), but **very poor sensitivity**. Only the strongest broadcasters on 19 m / 16 m / 13 m, and only with a long wire antenna. |
| Custom firmware + **USB/LSB** | ⚠️ Crude SSB. Can sometimes hear strong 10 m (28 MHz) ham signals. |
| **Si4732 mod** + supporting firmware | ✅ Real shortwave: AM + SSB, 1.8–30 MHz, plus MW/LW. See [05](05-hardware-mods.md#7-si4732-shortwavehf-receiver-mod--for-real-shortwave). |

**In short:** try it for fun on custom firmware, but for serious SW listening, do the Si4732 mod or get a dedicated receiver/SDR.

## Trying it on the UV-K5 (custom firmware)

1. Flash a firmware with extended low-frequency RX ([04](04-custom-firmware.md)).
2. VFO → enter 15.400 MHz (19 m band). Below 100 MHz you usually type a leading zero, e.g. `0 1 5 4 0 0`. Check your firmware's docs.
3. **Demodu → AM** (broadcast) or **USB/LSB** (ham/utility).
4. **Step → 5 kHz** (broadcast stations are on 5 kHz channels).
5. **Antenna:** clip **5–10 m of wire** to the antenna connector (via an SMA-to-BNC adapter and a clip lead). The stock antenna is useless on HF.
6. Best times: **daytime for higher bands** (13–19 m), **evening/night for lower bands** (31–49 m). The low bands are probably out of reach without the Si4732.

## Shortwave broadcast bands

| Band | Frequency (MHz) | Best time |
|------|-----------------|-----------|
| 120 m / 90 m / 60 m | 2.3 – 5.06 | Night (tropical bands) |
| 49 m | 5.900 – 6.200 | Evening/night |
| 41 m | 7.200 – 7.450 | Evening/night |
| 31 m | 9.400 – 9.900 | Evening/night |
| 25 m | 11.600 – 12.100 | Day & evening |
| 22 m | 13.570 – 13.870 | Daytime |
| 19 m | 15.100 – 15.800 | Daytime |
| 16 m | 17.480 – 17.900 | Daytime |
| 13 m | 21.450 – 21.850 | Daytime (solar-cycle dependent) |

## Other HF things worth hearing (better with the Si4732 or an SDR)

- **WWV / WWVH / CHU** time stations: 2.5, 5, **10**, 15, 20 MHz (WWV); **3.330, 7.850, 14.670 MHz** (CHU, Canada). Great for testing propagation.
- **HF aviation (oceanic ATC):** Gander, Shanwick and New York Oceanic use **USB** on published NAT frequency families in the 3–18 MHz range. Look up the current lists before tuning.
- **VOLMET** (aviation weather): USB.
- **Ham bands:** 40 m (7 MHz), 20 m (14 MHz), 10 m (28 MHz): LSB below 10 MHz, USB above.
- **Maritime HF:** USB, coast stations and weather.

## Better alternatives for shortwave

| Option | Approx. cost | Why |
|--------|-------------|-----|
| **Si4732 portable** (ATS-25/ATS-Mini class) | $40–80 | Pocket SW receiver with real SSB. Cheap and fun. |
| **Tecsun / Sangean / XHDATA** portable | $50–200 | Traditional SW portables with good audio |
| **RTL-SDR Blog V4** + laptop | ~$40 + antenna | Direct HF sampling, waterfall display, decodes digital modes. Covers airband too. |
| **SDRplay / Airspy HF+** | $100–250 | Serious SDR performance |
| **Web SDRs** (websdr.org, KiwiSDR network) | Free | Listen to remote receivers worldwide in your browser |

## Resources
- **Short-wave.info** / **EiBi** schedules: what's on the air and when
- **r/shortwave**, **SWLing Post** blog
