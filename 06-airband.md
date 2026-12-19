# 06 · Airband (Air Traffic Control) Listening

The UV-K5 receives **civil VHF airband (AM)** on the **stock** firmware. Custom firmware with the **AM fix** makes it noticeably better.

## The basics

| Item | Value |
|------|-------|
| Civil VHF airband (voice) | **118.000 – 136.975 MHz** |
| Navigation aids (no voice; VOR/ILS) | 108.000 – 117.975 MHz |
| Modulation | **AM** (not FM!) |
| Channel spacing | **25 kHz** (North America mostly); **8.33 kHz** (Europe, increasingly elsewhere) |
| Emergency / guard | **121.500 MHz** |
| Air-to-air (US/Canada) | 122.750, 123.450 MHz |
| Military UHF air | 225 – 400 MHz, AM. Receivable with custom firmware; **243.000 MHz** is UHF guard. |

## Radio setup

1. **VFO mode** (F + 3).
2. Enter an airband frequency, e.g. `1 2 1 5 0 0`.
3. **MENU → Demodu → AM**. (Most firmwares pick AM automatically in 108–136 MHz.)
4. **MENU → Step → 25 kHz** (or **8.33 kHz** in Europe).
5. **MENU → W/N → Wide**.
6. **Squelch** around **2–4**. Aircraft far away are weak; the tower nearby is strong.
7. Custom firmware: turn **AM fix** on if it's offered.

## What you'll hear (and where to find frequencies)

| Service | What it is | Activity |
|---------|-----------|----------|
| **ATIS** | Recorded airport weather/info loop | Always on. **Use it to test your setup.** |
| **Clearance Delivery** | IFR clearances before taxi | Busy at big airports |
| **Ground** | Taxi instructions | Strong signal near the airport |
| **Tower** | Takeoff/landing clearances | The classic one to listen to |
| **Approach/Departure** (TRACON) | Climb-outs and arrivals | Lots of traffic |
| **Center / ACC** | En-route high-altitude | You hear the **aircraft** (they're high), often not the ground station |
| **UNICOM / CTAF** | Uncontrolled airports | Pilots self-announce |

### Finding your local frequencies
- **US:** AirNav.com (search an airport ID), FAA Chart Supplement, SkyVector.com
- **Canada:** Canada Flight Supplement (CFS) via NAV CANADA; SkyVector also covers Canada
- **UK/Europe:** national AIP publications
- **Everywhere:** LiveATC.net lists frequencies and lets you compare with what you hear

### Use the spectrum analyzer
With custom firmware, open the spectrum view (usually **F + 5**) over 118–137 MHz near an airport. The busy frequencies show up as spikes when aircraft transmit.

On a V3 with F4HWN Fusion, the experimental **ACARS RX** app can decode the short data messages aircraft send ([04](04-custom-firmware.md#add-on-apps-v3--uv-k1-f4hwn-fusion)).

## Tips for better reception

- **Antenna length:** a ¼-wave for ~127 MHz is **~56 cm**. A telescopic whip pulled out to about that length beats the stock antenna for airband.
- **Height and line of sight** matter more than anything. Aircraft at altitude can be heard 150+ km away; ground stations only a few km.
- **Overload:** near FM broadcast towers (88–108 MHz), you may hear "ghost" FM audio on airband. A **FM broadcast band-stop filter** fixes it.
- **Scan lists:** put tower/ground/approach/ATIS for your local airport in one scan list. Scanning a few channels is better than VFO-scanning all of 118–137.
- **Dual watch:** e.g. Tower on A and Approach on B.

## Legality

- **US / Canada:** listening to aviation communications is generally legal. Don't **repeat/publish the content** for profit or use it to help commit a crime.
- **UK:** listening without a licence is technically restricted under the Wireless Telegraphy Act. In practice airband listening is widespread, but know your local law.
- **Never transmit on aviation frequencies.** The UV-K5 isn't certified for it, and interfering with ATC is a serious offence.
