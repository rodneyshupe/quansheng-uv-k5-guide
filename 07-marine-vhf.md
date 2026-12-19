# 07 · Marine VHF Listening

Marine VHF is **FM** in **156–162 MHz**, well inside the UV-K5's main receive range. It works on stock firmware.

## Radio setup

| Setting | Value |
|---------|-------|
| Demodu | **FM** |
| W/N | **Wide** (25 kHz) |
| Step | **25 kHz** (some newer channels use 12.5 kHz) |
| Squelch | 3–5 |
| Tones | **None** (OFF for R-CTCS/R-DCS) |

## Key channels (International / US / Canada)

| Ch | Freq (MHz) | Use |
|----|-----------|-----|
| **16** | **156.800** | **Distress, safety and calling.** The one to monitor. |
| 9 | 156.450 | Calling (recreational, US); intership |
| 13 | 156.650 | Bridge-to-bridge navigation safety (ships, tugs, bridges) |
| 6 | 156.300 | Intership safety; SAR coordination |
| 22A | 157.100 | US Coast Guard liaison & safety broadcasts (US) |
| 12 / 14 | 156.600 / 156.700 | Port operations / VTS (varies by port) |
| 68 | 156.425 | Non-commercial (marinas, recreational) |
| 69 | 156.475 | Non-commercial |
| 71 | 156.575 | Non-commercial |
| 72 | 156.625 | Intership, non-commercial |
| 78A | 156.925 | Non-commercial |
| 70 | 156.525 | **DSC (digital only)**: you'll hear data bursts, not voice |
| 24–28 | 161.800–162.000 (shore TX) | Marine operator / public correspondence (duplex) |

### Duplex channels
Some channels are **duplex**: the **ship** transmits on 156.xxx and the **shore station** on **+4.6 MHz** (160.xxx–162.xxx). To hear **both sides**, program both frequencies as separate memories, or use dual watch.

> ⚠️ **US vs International vs Canada:** some channels differ ("A" channels are simplex in the US/Canada and duplex internationally). Use a channel chart for **your** region. Canada also has its own continuous **marine weather** broadcasts (Ch 21B / WX channels).

## Weather

| Channel | Freq (MHz) |
|---------|-----------|
| WX1 | 162.550 |
| WX2 | 162.400 |
| WX3 | 162.475 |
| WX4 | 162.425 |
| WX5 | 162.450 |
| WX6 | 162.500 |
| WX7 | 162.525 |

In the US, **NOAA Weather Radio** broadcasts on these. In Canada, **Weatheradio Canada no longer broadcasts**: Environment and Climate Change Canada shut it down in March 2026 ([notice](https://www.canada.ca/en/environment-climate-change/services/weatheradio.html)). Some WX channels are still used on the coast by the **Coast Guard's Continuous Marine Broadcast** (marine forecasts and warnings), along with Ch 21B and 83B. Near the border you can also pick up NOAA stations from the US. On stock US firmware, **F + 5** scans the WX channels.

## Suggested scan list
`16 → 9 → 13 → 22A → 68 → 69 → 71 → 72 → WX(local)`
Or: **Dual watch** with **Ch 16** on A and a working channel on B.

**Shortcut:** CHIRP ships a ready-made list. **File → Open Stock Config → US Marine VHF Channels**, then copy the channels you want into your radio's tab. It's a US list: in Canada, check channel uses against the [Vancouver section](11-frequency-reference.md#marine-burrard-inlet--english-bay--vancouver-harbour) or the Coast Guard's RAMN.

**Ship tracking:** voice is only half of it. Ships also broadcast their position on AIS (161.975 / 162.025 MHz). The UV-K5 hears that as noise, but on a V3 with F4HWN Fusion the **AIS RX** app decodes it ([04](04-custom-firmware.md#add-on-apps-v3--uv-k1-f4hwn-fusion)).

## Antenna & range
- Marine VHF is **line of sight**. From shore you'll typically hear ships 10–30 km out and coast-guard stations much further.
- A dual-band 2 m antenna works well (156 MHz is close to 2 m).
- Get **height**: a balcony or hilltop makes a huge difference.

## Legality: receive vs transmit

- **Listening:** generally legal (US, Canada and most places).
- **Transmitting:** **don't.** Marine VHF transmitters must be **type-approved for marine use** (FCC Part 80 in the US, ISED RSS-182 in Canada), and in Canada (and internationally) the operator needs a **Restricted Operator Certificate – Maritime (ROC-M)**. The UV-K5 isn't approved for it.
- **If you're boating:** buy a proper **marine handheld with DSC**. In an emergency, DSC sends your position automatically, which the UV-K5 can't do.
