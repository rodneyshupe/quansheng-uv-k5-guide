# Vancouver Monitoring & Scanning

A field guide to listening around downtown Vancouver with a UV-K5 V3 on F4HWN Fusion v8: the False Creek ferries, the harbour floatplanes and SeaBus, BC Ferries, and YVR. It uses the radio's five configuration banks, one per outing, set up as described in the main guide's [Multi-Profile Setup](14-multi-profile.md) chapter.

> **Everything here is receive only.** The UV-K5 isn't approved for marine, aviation or business radio, and transmitting on them is illegal without the right licence and radio. Set **F Lock** to **DISABLE ALL**, or **CA HAM** if you're licensed (see [Transmit protection](14-multi-profile.md#other-settings-to-check-in-each-bank)).
>
> Frequencies were checked in December 2026 against the sources at the end. Business-radio listings in particular change without notice.

## The five profiles

| Bank | Profile | Channel file | Scan lists |
|---|---|---|---|
| **CFG M** | False Creek ferries and marinas | [cfg-m-false-creek.csv](chirp/profiles/cfg-m-false-creek.csv) | 1 `MAR`, 2 `FRS` |
| **CFG 1** | Vancouver Harbour: floatplanes, heliport, SeaBus | [cfg-1-harbour.csv](chirp/profiles/cfg-1-harbour.csv) | 1 `AIR`, 2 `MAR`, 3 `FRS` |
| **CFG 2** | BC Ferries: terminals and the Strait | [cfg-2-bc-ferries.csv](chirp/profiles/cfg-2-bc-ferries.csv) | 1 `MAR`, 2 `BCF` |
| **CFG 3** | YVR airport | [cfg-3-yvr.csv](chirp/profiles/cfg-3-yvr.csv) | 1 `TWR`, 2 `APP` |
| **CFG 4** | Everything: the full Vancouver list | [vancouver-bc.csv](chirp/vancouver-bc.csv) | 1 `MAR`, 2 `HAM`, 3 `AIR` |

**Loading them:** for each bank, switch to it on the radio (MENU → SetCfg), download in CHIRP, paste the file's rows, then set each channel's **Scanlists** column from the `[L1 MAR]`-style tag in its comment (CSV files can't carry scan lists). Name the lists in CHIRP's Settings. Channels tagged `[skip]` are continuous broadcasts (ATIS, marine weather): set them to **OFF** so a scan doesn't park on them, and tune to them by hand. Full steps are in [Program each bank with CHIRP](14-multi-profile.md#program-each-bank-with-chirp).

**Channels in more than one list:** the firmware stores one list number per channel, so a channel can be in one list or in ALL of them. Ch 16 and Ch 12 are good candidates for ALL. See [Scan lists inside a bank](14-multi-profile.md#scan-lists-inside-a-bank) for other ways round it.

For **CFG 4**, set memories 1–88 to list 1, 101–117 to list 2, 121–153 to list 3, and 91–95 (weather) to OFF. Setting Ch 16 to **ALL** keeps it in every scan.

## Settings for all five banks

| Menu | Setting | Why |
|---|---|---|
| ChDisp | NAME + FREQ | Names like `YHC TWR` tell you what you're hearing |
| ScnRev | CARRIER 2–3 s | Long enough to catch the reply after a pilot or skipper calls |
| SQL | 2 (1 for distant airband at YVR) | Blocks downtown noise but still opens for 0.5 W FRS radios |
| AM Fix | On | Stops strong nearby AM signals from distorting |
| ScPri / PriCh1 | On / Ch 16 (marine banks) or the tower (air banks) | Keeps checking the most important channel during a scan |

## CFG M: False Creek ferries and marinas

**What you'll hear:** the small passenger ferries (False Creek Ferries and Aquabus), pleasure boats, marina staff and Coast Guard traffic in False Creek and English Bay.

The ferry companies don't publish their own frequencies. Underway they use ordinary marine VHF. At the docks, staff may use licence-exempt FRS/GMRS walkie-talkies, which is why this bank has an FRS list. Which ones they use, if any, is unconfirmed: see [Finding unlisted frequencies](#finding-unlisted-frequencies).

| Mem | Name | Freq | Mode | List | Use |
|-----|------|------|------|------|-----|
| 1 | `CH16` | 156.800 | FM | 1 MAR | Distress/calling |
| 2 | `CH12 VTS` | 156.600 | FM | 1 MAR | Vancouver Harbour traffic |
| 3 | `CH66A` | 156.325 | FM | 1 MAR | Marinas 1W |
| 4 | `CH68` | 156.425 | FM | 1 MAR | Pleasure craft |
| 5 | `CH69` | 156.475 | FM | 1 MAR | Pleasure craft |
| 6 | `CH73` | 156.675 | FM | 1 MAR | Pleasure craft |
| 7 | `CH72` | 156.625 | FM | 1 MAR | Intership |
| 8 | `CH09` | 156.450 | FM | 1 MAR | Intership/shipshore |
| 9 | `CH06` | 156.300 | FM | 1 MAR | Intership safety |
| 10 | `CH83A CG` | 157.175 | FM | 1 MAR | Coast Guard working |
| 11 | `CH13 US` | 156.650 | FM | 1 MAR | US bridge-to-bridge |
| 12 | `CH14 US` | 156.700 | FM | 1 MAR | US bridge-to-bridge |
| 13 | `WX1 CMB` | 162.550 | FM | OFF (skip) | CG marine bcast Watts Pt |
| 31–52 | `FRS 1`–`FRS 22` | 462.550–467.7125 | NFM | 2 FRS | All 22 FRS/GMRS channels (1–7 and 15–22 on 462 MHz, 8–14 on 467 MHz) |

**Where:** anywhere on the seawall between Granville Island, Yaletown and the Maritime Museum. Ch 66A (marinas) and the FRS channels are low power, so you need to be close.

**Tips:**

- Ch 12 is the Coast Guard's traffic channel for the whole harbour, not just False Creek. It's busiest near the mouth of False Creek and English Bay.
- Ch 13 and 14 (`CH13 US`, `CH14 US`) aren't used in Canada, but US ships near the border use them. Turn them OFF if they only add noise.
- If the FRS list keeps stopping on kids' walkie-talkies, turn list 2 off and scan list 1 only.

## CFG 1: Vancouver Harbour

**What you'll hear:** Harbour Air, Seair and other floatplanes at the Vancouver Harbour water aerodrome (CYHC), Helijet at the heliport by Waterfront Station, the SeaBus and freighters crossing Burrard Inlet, and the YVR terminal controllers who hand the floatplanes off.

Floatplanes and the SeaBus share the same stretch of water between Canada Place and Lonsdale Quay. Listening to both the tower and Ch 12 lets you hear the tower hold a departure while a SeaBus crosses.

| Mem | Name | Freq | Mode | List | Use |
|-----|------|------|------|------|-----|
| 1 | `YHC TWR` | 118.400 | AM | 1 AIR | Harbour floatplane twr/ATF |
| 2 | `YHC CLR` | 125.350 | AM | 1 AIR | Harbour clearance |
| 3 | `HELIPORT` | 122.350 | AM | 1 AIR | Harbour heliport |
| 4 | `HELIJET 1` | 130.050 | AM | 1 AIR | Helijet ops |
| 5 | `HELIJET 2` | 131.250 | AM | 1 AIR | Helijet ops |
| 6 | `YVR TML` | 125.200 | AM | 1 AIR | YVR terminal TRSA |
| 7 | `YVR ARR O` | 128.600 | AM | 1 AIR | YVR arrival outer |
| 8 | `PAC RADIO` | 123.150 | AM | 1 AIR | Pacific Radio FIC |
| 9 | `GUARD` | 121.500 | AM | 1 AIR | Air emergency |
| 10 | `YHC ATIS` | 126.800 | AM | OFF (skip) | Harbour ATIS |
| 21 | `CH12 VTS` | 156.600 | FM | 2 MAR | Vancouver Harbour traffic |
| 22 | `CH16` | 156.800 | FM | 2 MAR | Distress/calling |
| 23 | `CH06` | 156.300 | FM | 2 MAR | Intership safety |
| 24 | `CH68` | 156.425 | FM | 2 MAR | Pleasure craft |
| 25 | `CH66A` | 156.325 | FM | 2 MAR | Marinas 1W |
| 26 | `CH83A CG` | 157.175 | FM | 2 MAR | Coast Guard working |
| 27 | `CH13 US` | 156.650 | FM | 2 MAR | US bridge-to-bridge |
| 28 | `CH14 US` | 156.700 | FM | 2 MAR | US bridge-to-bridge |
| 29 | `WX1 CMB` | 162.550 | FM | OFF (skip) | CG marine bcast Watts Pt |
| 41–62 | `FRS 1`–`FRS 22` | 462.550–467.7125 | NFM | 3 FRS | All 22 FRS/GMRS channels (1–7 and 15–22 on 462 MHz, 8–14 on 467 MHz) |

**Where:** Coal Harbour seawall, Canada Place, Waterfront Station, or Lonsdale Quay.

**Tips:**

- **Watch both at once:** set **RxMode** to **DUAL RX RESPOND**, put `YHC TWR` (118.400 AM) on VFO A and `CH12 VTS` (156.600 FM) on VFO B.
- The CYHC tower is open about 14:00–01:00 UTC, or until half an hour after sunset. When it's closed, 118.400 is the traffic frequency pilots use to announce themselves.
- Check `YHC ATIS` (126.800) by hand to hear the weather and which way planes are landing.
- **See the ships:** the **AIS RX** app (F4HWN Fusion on V3) decodes ship positions from AIS, so you can tell which vessel is talking on Ch 12. See the main guide's [Custom Firmware](04-custom-firmware.md#add-on-apps-v3--uv-k1-f4hwn-fusion) chapter.
- **SeaBus:** TransLink's own SeaBus radios moved to E-Comm's encrypted network in 2023, so you can't hear dispatch. The vessels themselves still talk to traffic on Ch 12.

## CFG 2: BC Ferries

**What you'll hear:** ferries calling Coast Guard traffic on the way across, and terminal staff loading cars at Horseshoe Bay and Tsawwassen.

| Mem | Name | Freq | Mode | List | Use |
|-----|------|------|------|------|-----|
| 1 | `CH16` | 156.800 | FM | 1 MAR | Distress/calling |
| 2 | `CH12 VTS` | 156.600 | FM | 1 MAR | Vancouver Harbour traffic |
| 3 | `CH11 VTS` | 156.550 | FM | 1 MAR | Victoria Traffic Georgia St |
| 4 | `CH71 VTS` | 156.575 | FM | 1 MAR | Victoria Traffic north |
| 5 | `CH06` | 156.300 | FM | 1 MAR | Intership safety |
| 6 | `CH08` | 156.400 | FM | 1 MAR | Intership |
| 7 | `CH13 US` | 156.650 | FM | 1 MAR | US bridge-to-bridge |
| 8 | `CH14 US` | 156.700 | FM | 1 MAR | US bridge-to-bridge |
| 9 | `WX1 CMB` | 162.550 | FM | OFF (skip) | CG marine bcast Watts Pt |
| 10 | `WX3 CMB` | 162.475 | FM | OFF (skip) | CG marine bcast Bowen Is |
| 21 | `BCF OPS` | 155.910 | FM | 2 BCF | Fleet ship-to-terminal ops |
| 22 | `BCF RPT` | 172.170 | FM | 2 BCF | Onboard repeater (various DCS) |
| 23 | `BCF HSB` | 460.175 | NFM | 2 BCF | Horseshoe Bay terminal/loading |
| 24 | `BCF TSA` | 463.7625 | NFM | 2 BCF | Tsawwassen terminal/loading |
| 25 | `BCF LOAD1` | 458.1125 | FM | 2 BCF | Loading all terminals |
| 26 | `BCF LOAD2` | 458.6375 | FM | 2 BCF | Loading all terminals |
| 27 | `BCF DUKE` | 453.0625 | NFM | 2 BCF | Duke Point terminal ops |
| 28 | `BCF DB/HB` | 469.7125 | NFM | 2 BCF | Dep Bay/HSB traffic ctl (tone 100.0) |

**Where:** in the holding lanes at Horseshoe Bay or Tsawwassen, and on board.

**Tips:**

- **In the lanes:** scan list 2 (`BCF`) for loading crews and ship-to-terminal calls on 155.910.
- **Underway:** scan list 1 (`MAR`). Which Coast Guard channel you hear depends on where you are: **Ch 12** in Howe Sound and the harbour, **Ch 11** in the Strait of Georgia south of Ballenas Island and Merry Island (both the Tsawwassen and Horseshoe Bay–Departure Bay crossings), **Ch 71** further north.
- **Horseshoe Bay–Departure Bay:** watch Ch 12 and Ch 11 together (RxMode DUAL) to catch the handoff as the ferry leaves Howe Sound past Bowen Island.
- `BCF DB/HB` (469.7125) uses a 100.0 Hz tone, so the CSV sets tone squelch to keep other users out. Clear it if you hear nothing.
- Crew radios on 460.4625 are digital (DMR) and are left out, since the UV-K5 can't decode them. The Departure Bay loading channel (467.54875) is also left out, because it's off the radio's tuning steps.

## CFG 3: YVR airport

**What you'll hear:** YVR's control tower, ground and clearance controllers and the terminal (approach and departure) controllers.

YVR has two parallel runways, each with its own tower and ground controller: **north** (08L/26R) and **south** (08R/26L).

| Mem | Name | Freq | Mode | List | Use |
|-----|------|------|------|------|-----|
| 1 | `YVR TWR S` | 118.700 | AM | 1 TWR | YVR tower south |
| 2 | `YVR TWR N` | 119.550 | AM | 1 TWR | YVR tower north |
| 3 | `YVR TWR V` | 125.650 | AM | 1 TWR | YVR tower VFR |
| 4 | `YVR GND S` | 121.700 | AM | 1 TWR | YVR ground south |
| 5 | `YVR GND N` | 127.150 | AM | 1 TWR | YVR ground north |
| 6 | `YVR CLR` | 121.400 | AM | 1 TWR | YVR clearance |
| 7 | `YVR TWR O` | 124.025 | AM | 1 TWR | YVR tower outer |
| 8 | `YVR TWR B` | 120.150 | AM | 1 TWR | YVR tower backup |
| 9 | `YVR ATIS` | 124.600 | AM | OFF (skip) | YVR ATIS |
| 21 | `YVR ARR O` | 128.600 | AM | 2 APP | YVR arrival outer |
| 22 | `YVR ARR I` | 133.100 | AM | 2 APP | YVR arrival inner |
| 23 | `YVR DEP S` | 132.300 | AM | 2 APP | YVR departure south |
| 24 | `YVR DEP N` | 126.125 | AM | 2 APP | YVR departure north |
| 25 | `YVR TML` | 125.200 | AM | 2 APP | YVR terminal TRSA |
| 26 | `PAC RADIO` | 123.150 | AM | 2 APP | Pacific Radio FIC |
| 27 | `GUARD` | 121.500 | AM | 2 APP | Air emergency |
| 28 | `YVR ILS 1` | 120.500 | AM | 2 APP | ILS monitor |
| 29 | `YVR ILS 2` | 120.800 | AM | 2 APP | ILS monitor |
| 30 | `YVR ILS 3` | 128.175 | AM | 2 APP | ILS monitor |
| 31 | `YVR ARR 2` | 134.225 | AM | 2 APP | YVR arrival (less used) |

**Where:**

- **Larry Berg Flight Path Park** (Templeton, Sea Island) or anywhere near the airport: scan list 1 (`TWR`) for take-offs, landings and taxiing.
- **From downtown:** ground and tower transmitters are hard to hear through buildings 10 km away. Scan list 2 (`APP`) instead: the terminal controllers and aircraft in the air come in clearly.

**Tips:**

- Listen to `YVR ATIS` (124.600) first to hear whether YVR is landing to the west (26L/26R) or east (08L/08R).
- Set squelch to 1 for distant aircraft over the Strait.
- The ILS monitor frequencies are used when both runways have parallel approaches at once, so they're often quiet.
- `YVR ARR 2` (134.225) isn't on RadioReference's list; it comes from older listings and may no longer be in use.
- Controllers talk fast: CARRIER 2 s scan resume keeps you on a channel long enough for the pilot's readback.

## CFG 4: everything

The full 99-channel [vancouver-bc.csv](chirp/vancouver-bc.csv) from the main guide, which also covers the nearby Boundary Bay (CZBB) and Pitt Meadows (CYPK) airports: every West Coast marine channel, ham repeaters, all local airband and the Coast Guard weather broadcasts. Use it when you don't know what you'll want. The channel tables are in the main guide's [Vancouver frequency reference](11-frequency-reference.md#local-vancouver-bc-downtown).

## Finding unlisted frequencies

Some local operators, the False Creek ferries among them, don't publish their frequencies.

- **Frequency copy (F + 4):** stand near someone transmitting on a handheld and press **F + 4**. The radio finds the frequency and any CTCSS/DCS tone, and you can save it to a channel. It only works at close range.
- **Spectrum analyzer (F + 5):** shows activity across a band. Centre it on **156.500** for marine VHF, or **462.6375** / **467.6375** for FRS/GMRS, and watch for spikes.
- **Licence records:** business radio licences in Canada are public. Search the company name in ISED's [Spectrum Management System][ised-sms].
- **RadioReference:** the [BC Ferries][rr-bcf] page is an example of a community-maintained listing.

## Sources

- **Marine:** [CPS West Coast VHF channel list][cps-vhf], [Coast Guard RAMN 2026][ramn-p2] (VTS sectors and broadcasts)
- **Air:** [RadioReference CYVR][rr-yvr] (updated August 2026), [SkyVector CYHC][sv-cyhc], [SkyVector CYVR][sv-cyvr], [canairradio.ca][canair]
- **BC Ferries:** [RadioReference BC Ferries][rr-bcf] (updated July 2025), [VE7NA scanning list][ve7na]
- **FRS/GMRS:** [VE7NA scanning list][ve7na]
- **Firmware:** [F4HWN for UV-K1 / UV-K5 V3][fw]

[cps-vhf]: https://vpsboat.org/vhf_channels.pdf
[ramn-p2]: https://www.canada.ca/en/canadian-coast-guard/corporate/publications/radio-aids-marine-navigation/facilities-information.html
[sv-cyhc]: https://skyvector.com/airport/CYHC/Vancouver-Harbour-Airport
[sv-cyvr]: https://skyvector.com/airport/CYVR/Vancouver-International-Airport
[canair]: https://canairradio.ca/bc.html
[rr-bcf]: https://www.radioreference.com/db/aid/6027
[rr-yvr]: https://www.radioreference.com/db/aid/2548
[ve7na]: https://ve7na.ca/wp-content/uploads/2024/01/Scanning-Frequencies-1.pdf
[ised-sms]: https://sms-sgs.ic.gc.ca/
[fw]: https://github.com/armel/uv-k1-k5v3-firmware-custom
