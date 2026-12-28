# Vancouver Monitoring & Scanning

A field guide to listening around downtown Vancouver with a UV-K5 V3 on F4HWN Fusion v8: the False Creek ferries, the harbour floatplanes and SeaBus, BC Ferries, and YVR and the other local airports. It uses the radio's five configuration banks, one per outing, set up as described in the main guide's [Multi-Profile Setup](14-multi-profile.md) chapter.

> **Everything here is receive only.** The UV-K5 isn't approved for marine, aviation or business radio, and transmitting on them is illegal without the right licence and radio. Set **F Lock** to **DISABLE ALL**, or **CA HAM** if you're licensed (see [Transmit protection](14-multi-profile.md#other-settings-to-check-in-each-bank)).
>
> Frequencies were checked in December 2026 against the sources at the end. Business-radio listings in particular change without notice.

## The five profiles

| Bank | Profile | Channel file | Scan lists |
|---|---|---|---|
| **CFG M** | Everything: the full Vancouver list | [cfg-m-vancouver_bc_full.csv](chirp/profiles/cfg-m-vancouver_bc_full.csv) | 1 `MAR`, 2 `HAM`, 3 `AIR`, 4 `FRS` |
| **CFG 1** | False Creek ferries and marinas | [cfg-1-false-creek.csv](chirp/profiles/cfg-1-false-creek.csv) | 1 `MAR`, 2 `FRS` |
| **CFG 2** | Vancouver Harbour: floatplanes, heliport, SeaBus | [cfg-2-harbour.csv](chirp/profiles/cfg-2-harbour.csv) | 1 `AIR`, 2 `MAR`, 3 `FRS` |
| **CFG 3** | BC Ferries: terminals and the Strait | [cfg-3-bc-ferries.csv](chirp/profiles/cfg-3-bc-ferries.csv) | 1 `MAR`, 2 `BCF` |
| **CFG 4** | Airports: YVR and the other Lower Mainland airports | [cfg-4-airports.csv](chirp/profiles/cfg-4-airports.csv) | 1 `TWR`, 2 `APP`, 3 `ZBB`, 4 `YPK`, 5 `YNJ`, 6 `YXX`, 7 `YHC` |

**Why this order:** CFG M is where the radio starts after a firmware update or a Multiboot change, so it holds the general-purpose list. The other four are for particular outings, from False Creek outwards.

**Loading them:** for each bank, switch to it on the radio (MENU → SetCfg), download in CHIRP, paste the file's rows, then set each channel's **Scanlists** column from the `[L1 MAR]`-style tag in its comment (CSV files can't carry scan lists). Name the lists in CHIRP's Settings. Channels tagged `[skip]` are continuous broadcasts (ATIS, marine weather): set them to **OFF** so a scan doesn't park on them, and tune to them by hand. Full steps are in [Program each bank with CHIRP](14-multi-profile.md#program-each-bank-with-chirp).

**Memory numbers:** marine channels sit at their channel number (Ch 16 is memory 16), as in the full list, and every channel the profiles share with the full list keeps the same number. Airband not in the full list is at 154–167, the BC Ferries business channels at 181–188, and FRS above everything else: FRS channel *n* is memory 200 + *n* (201–222). When you paste them in with CHIRP, check each channel lands on the memory in its Location column (the quick start's [Step 12](00-quick-start.md#step-12-load-one-profile) shows how).

**Channels in more than one list:** the firmware stores one list number per channel, so a channel can be in one list or in ALL of them. Ch 16 and Ch 12 are good candidates for ALL. See [Scan lists inside a bank](14-multi-profile.md#scan-lists-inside-a-bank) for other ways round it.

## Settings for all five banks

| Menu | Setting | Why |
|---|---|---|
| ChDisp | NAME + FREQ | Names like `YHC TWR` tell you what you're hearing |
| ScnRev | CARRIER 2–3 s | Long enough to catch the reply after a pilot or skipper calls |
| SQL | 2 (1 for distant airband at YVR) | Blocks downtown noise but still opens for 0.5 W FRS radios |
| AM Fix | On | Stops strong nearby AM signals from distorting |
| ScPri / PriCh1 | On / Ch 16 (marine banks) or the tower (air banks) | Keeps checking the most important channel during a scan |

## CFG M: everything

All 135 channels in [cfg-m-vancouver_bc_full.csv](chirp/profiles/cfg-m-vancouver_bc_full.csv): every West Coast marine channel, the Coast Guard weather broadcasts, ham repeaters, all the airband from the Airports profile, and the 22 FRS channels. Every channel in the other four profiles is here too, at the same memory number. Use it when you don't know what you'll want.

| Memories | Contents | List |
|---|---|---|
| 1–88 | Marine, at its channel number | 1 `MAR` |
| 91–95 | Weather and Coast Guard broadcasts | OFF (skip) |
| 101–117 | Ham repeaters, simplex, APRS, ISS, SO-50 | 2 `HAM` |
| 121–167 | Airband; the six ATIS channels are OFF (skip) | 3 `AIR` |
| 201–222 | FRS 1–22 | 4 `FRS` |

The tags in the comments give the same lists. Setting Ch 16 to **ALL** keeps it in every scan. The full channel tables are in the main guide's [Vancouver frequency reference](11-frequency-reference.md#local-vancouver-bc-downtown).

## CFG 1: False Creek ferries and marinas

**What you'll hear:** the small passenger ferries (False Creek Ferries and Aquabus), pleasure boats, marina staff and Coast Guard traffic in False Creek and English Bay.

The ferry companies don't publish their own frequencies. Underway they use ordinary marine VHF. At the docks, staff may use licence-exempt FRS/GMRS walkie-talkies, which is why this bank has an FRS list. Which ones they use, if any, is unconfirmed: see [Finding unlisted frequencies](#finding-unlisted-frequencies).

| Mem | Name | Freq | Mode | List | Use |
|-----|------|------|------|------|-----|
| 6 | `CH06` | 156.300 | FM | 1 MAR | Intership safety |
| 9 | `CH09` | 156.450 | FM | 1 MAR | Intership/shipshore |
| 12 | `CH12 VTS` | 156.600 | FM | 1 MAR | Vancouver Harbour traffic |
| 13 | `CH13 US` | 156.650 | FM | 1 MAR | US bridge-to-bridge |
| 14 | `CH14 US` | 156.700 | FM | 1 MAR | US bridge-to-bridge |
| 16 | `CH16` | 156.800 | FM | 1 MAR | Distress/calling |
| 201–222 | `FRS 1`–`FRS 22` | 462.550–467.7125 | NFM | 2 FRS | All 22 FRS/GMRS channels (1–7 and 15–22 on 462 MHz, 8–14 on 467 MHz) |
| 66 | `CH66A` | 156.325 | FM | 1 MAR | Marinas 1W |
| 68 | `CH68` | 156.425 | FM | 1 MAR | Pleasure craft |
| 69 | `CH69` | 156.475 | FM | 1 MAR | Pleasure craft |
| 72 | `CH72` | 156.625 | FM | 1 MAR | Intership |
| 73 | `CH73` | 156.675 | FM | 1 MAR | Pleasure craft |
| 83 | `CH83A CG` | 157.175 | FM | 1 MAR | Coast Guard working |
| 91 | `WX1 CMB` | 162.550 | FM | OFF (skip) | CG marine bcast Watts Pt |

**Where:** anywhere on the seawall between Granville Island, Yaletown and the Maritime Museum. Ch 66A (marinas) and the FRS channels are low power, so you need to be close.

**Tips:**

- Ch 12 is the Coast Guard's traffic channel for the whole harbour, not just False Creek. It's busiest near the mouth of False Creek and English Bay.
- Ch 13 and 14 (`CH13 US`, `CH14 US`) aren't used in Canada, but US ships near the border use them. Turn them OFF if they only add noise.
- If the FRS list keeps stopping on kids' walkie-talkies, turn list 2 off and scan list 1 only.

## CFG 2: Vancouver Harbour

**What you'll hear:** Harbour Air, Seair and other floatplanes at the Vancouver Harbour water aerodrome (CYHC), Helijet at the heliport by Waterfront Station, the SeaBus and freighters crossing Burrard Inlet, and the YVR terminal controllers who hand the floatplanes off.

Floatplanes and the SeaBus share the same stretch of water between Canada Place and Lonsdale Quay. Listening to both the tower and Ch 12 lets you hear the tower hold a departure while a SeaBus crosses.

| Mem | Name | Freq | Mode | List | Use |
|-----|------|------|------|------|-----|
| 6 | `CH06` | 156.300 | FM | 2 MAR | Intership safety |
| 12 | `CH12 VTS` | 156.600 | FM | 2 MAR | Vancouver Harbour traffic |
| 13 | `CH13 US` | 156.650 | FM | 2 MAR | US bridge-to-bridge |
| 14 | `CH14 US` | 156.700 | FM | 2 MAR | US bridge-to-bridge |
| 16 | `CH16` | 156.800 | FM | 2 MAR | Distress/calling |
| 201–222 | `FRS 1`–`FRS 22` | 462.550–467.7125 | NFM | 3 FRS | All 22 FRS/GMRS channels (1–7 and 15–22 on 462 MHz, 8–14 on 467 MHz) |
| 66 | `CH66A` | 156.325 | FM | 2 MAR | Marinas 1W |
| 68 | `CH68` | 156.425 | FM | 2 MAR | Pleasure craft |
| 83 | `CH83A CG` | 157.175 | FM | 2 MAR | Coast Guard working |
| 91 | `WX1 CMB` | 162.550 | FM | OFF (skip) | CG marine bcast Watts Pt |
| 121 | `GUARD` | 121.500 | AM | 1 AIR | Air emergency |
| 124 | `YHC TWR` | 118.400 | AM | 1 AIR | Harbour floatplane twr/ATF |
| 125 | `YHC ATIS` | 126.800 | AM | OFF (skip) | Harbour ATIS |
| 126 | `YHC CLR` | 125.350 | AM | 1 AIR | Harbour clearance |
| 127 | `HELIPORT` | 122.350 | AM | 1 AIR | Harbour heliport |
| 128 | `HELIJET 1` | 130.050 | AM | 1 AIR | Helijet ops |
| 129 | `HELIJET 2` | 131.250 | AM | 1 AIR | Helijet ops |
| 137 | `YVR ARR O` | 128.600 | AM | 1 AIR | YVR arrival outer |
| 141 | `YVR TML` | 125.200 | AM | 1 AIR | YVR terminal TRSA |
| 146 | `PAC RADIO` | 123.150 | AM | 1 AIR | Pacific Radio FIC |

**Where:** Coal Harbour seawall, Canada Place, Waterfront Station, or Lonsdale Quay.

**Tips:**

- **Watch both at once:** set **RxMode** to **DUAL RX RESPOND**, put `YHC TWR` (118.400 AM) on VFO A and `CH12 VTS` (156.600 FM) on VFO B.
- The CYHC tower is open about 14:00–01:00 UTC, or until half an hour after sunset. When it's closed, 118.400 is the traffic frequency pilots use to announce themselves.
- Check `YHC ATIS` (126.800) by hand to hear the weather and which way planes are landing.
- **See the ships:** the **AIS RX** app (F4HWN Fusion on V3) decodes ship positions from AIS, so you can tell which vessel is talking on Ch 12. See the main guide's [Custom Firmware](04-custom-firmware.md#add-on-apps-v3--uv-k1-f4hwn-fusion) chapter.
- **SeaBus:** TransLink's own SeaBus radios moved to E-Comm's encrypted network in 2023, so you can't hear dispatch. The vessels themselves still talk to traffic on Ch 12.

## CFG 3: BC Ferries

**What you'll hear:** ferries calling Coast Guard traffic on the way across, and terminal staff loading cars at Horseshoe Bay and Tsawwassen.

| Mem | Name | Freq | Mode | List | Use |
|-----|------|------|------|------|-----|
| 6 | `CH06` | 156.300 | FM | 1 MAR | Intership safety |
| 8 | `CH08` | 156.400 | FM | 1 MAR | Intership |
| 11 | `CH11 VTS` | 156.550 | FM | 1 MAR | Victoria Traffic Georgia St |
| 12 | `CH12 VTS` | 156.600 | FM | 1 MAR | Vancouver Harbour traffic |
| 13 | `CH13 US` | 156.650 | FM | 1 MAR | US bridge-to-bridge |
| 14 | `CH14 US` | 156.700 | FM | 1 MAR | US bridge-to-bridge |
| 16 | `CH16` | 156.800 | FM | 1 MAR | Distress/calling |
| 71 | `CH71 VTS` | 156.575 | FM | 1 MAR | Victoria Traffic north |
| 91 | `WX1 CMB` | 162.550 | FM | OFF (skip) | CG marine bcast Watts Pt |
| 93 | `WX3 CMB` | 162.475 | FM | OFF (skip) | CG marine bcast Bowen Is |
| 181 | `BCF OPS` | 155.910 | FM | 2 BCF | Fleet ship-to-terminal ops |
| 182 | `BCF RPT` | 172.170 | FM | 2 BCF | Onboard repeater (various DCS) |
| 183 | `BCF HSB` | 460.175 | NFM | 2 BCF | Horseshoe Bay terminal/loading |
| 184 | `BCF TSA` | 463.7625 | NFM | 2 BCF | Tsawwassen terminal/loading |
| 185 | `BCF LOAD1` | 458.1125 | FM | 2 BCF | Loading all terminals |
| 186 | `BCF LOAD2` | 458.6375 | FM | 2 BCF | Loading all terminals |
| 187 | `BCF DUKE` | 453.0625 | NFM | 2 BCF | Duke Point terminal ops |
| 188 | `BCF DB/HB` | 469.7125 | NFM | 2 BCF | Dep Bay/HSB traffic ctl (tone 100.0) |

**Where:** in the holding lanes at Horseshoe Bay or Tsawwassen, and on board.

**Tips:**

- **In the lanes:** scan list 2 (`BCF`) for loading crews and ship-to-terminal calls on 155.910.
- **Underway:** scan list 1 (`MAR`). Which Coast Guard channel you hear depends on where you are: **Ch 12** in Howe Sound and the harbour, **Ch 11** in the Strait of Georgia south of Ballenas Island and Merry Island (both the Tsawwassen and Horseshoe Bay–Departure Bay crossings), **Ch 71** further north.
- **Horseshoe Bay–Departure Bay:** watch Ch 12 and Ch 11 together (RxMode DUAL) to catch the handoff as the ferry leaves Howe Sound past Bowen Island.
- `BCF DB/HB` (469.7125) uses a 100.0 Hz tone, so the CSV sets tone squelch to keep other users out. Clear it if you hear nothing.
- Crew radios on 460.4625 are digital (DMR) and are left out, since the UV-K5 can't decode them. The Departure Bay loading channel (467.54875) is also left out, because it's off the radio's tuning steps.

## CFG 4: Airports

**What you'll hear:** YVR's control tower, ground and clearance controllers and the terminal (approach and departure) controllers, plus the towers at Boundary Bay, Pitt Meadows, Langley, Abbotsford and Vancouver Harbour. Each airport has its own scan list, so you can scan one airport or all of them.

### YVR (lists 1 and 2)

YVR has two parallel runways, each with its own tower and ground controller: **north** (08L/26R) and **south** (08R/26L).

| Mem | Name | Freq | Mode | List | Use |
|-----|------|------|------|------|-----|
| 134 | `YVR TWR S` | 118.700 | AM | 1 TWR | YVR tower south |
| 135 | `YVR TWR N` | 119.550 | AM | 1 TWR | YVR tower north |
| 136 | `YVR TWR V` | 125.650 | AM | 1 TWR | YVR tower VFR |
| 132 | `YVR GND S` | 121.700 | AM | 1 TWR | YVR ground south |
| 133 | `YVR GND N` | 127.150 | AM | 1 TWR | YVR ground north |
| 131 | `YVR CLR` | 121.400 | AM | 1 TWR | YVR clearance |
| 154 | `YVR TWR O` | 124.025 | AM | 1 TWR | YVR tower outer |
| 155 | `YVR TWR B` | 120.150 | AM | 1 TWR | YVR tower backup |
| 130 | `YVR ATIS` | 124.600 | AM | OFF (skip) | YVR ATIS |
| 137 | `YVR ARR O` | 128.600 | AM | 2 APP | YVR arrival outer |
| 138 | `YVR ARR I` | 133.100 | AM | 2 APP | YVR arrival inner |
| 139 | `YVR DEP S` | 132.300 | AM | 2 APP | YVR departure south |
| 140 | `YVR DEP N` | 126.125 | AM | 2 APP | YVR departure north |
| 141 | `YVR TML` | 125.200 | AM | 2 APP | YVR terminal TRSA |
| 146 | `PAC RADIO` | 123.150 | AM | 2 APP | Pacific Radio FIC |
| 121 | `GUARD` | 121.500 | AM | 2 APP | Air emergency |
| 156 | `YVR ILS 1` | 120.500 | AM | 2 APP | ILS monitor |
| 157 | `YVR ILS 2` | 120.800 | AM | 2 APP | ILS monitor |
| 158 | `YVR ILS 3` | 128.175 | AM | 2 APP | ILS monitor |
| 159 | `YVR ARR 2` | 134.225 | AM | 2 APP | YVR arrival (less used) |

**Where (YVR):**

- **Larry Berg Flight Path Park** (Templeton, Sea Island) or anywhere near the airport: scan list 1 (`TWR`) for take-offs, landings and taxiing.
- **From downtown:** ground and tower transmitters are hard to hear through buildings 10 km away. Scan list 2 (`APP`) instead: the terminal controllers and aircraft in the air come in clearly.

**Tips (YVR):**

- Listen to `YVR ATIS` (124.600) first to hear whether YVR is landing to the west (26L/26R) or east (08L/08R).
- Set squelch to 1 for distant aircraft over the Strait.
- The ILS monitor frequencies are used when both runways have parallel approaches at once, so they're often quiet.
- `YVR ARR 2` (134.225) isn't on RadioReference's list; it comes from older listings and may no longer be in use.
- Controllers talk fast: CARRIER 2 s scan resume keeps you on a channel long enough for the pilot's readback.

### Other Lower Mainland airports (lists 3–7)

The table is grouped by airport. In memory order, the airports' channels are mixed together, because each keeps its number from the full list where it has one.

| Mem | Name | Freq | Mode | List | Use |
|-----|------|------|------|------|-----|
| 147 | `ZBB TWR` | 118.100 | AM | 3 ZBB | Boundary Bay tower (inner) |
| 160 | `ZBB TWR O` | 127.600 | AM | 3 ZBB | Boundary Bay tower (outer) |
| 148 | `ZBB GND` | 124.300 | AM | 3 ZBB | Boundary Bay ground |
| 149 | `ZBB ATIS` | 125.500 | AM | OFF (skip) | Boundary Bay ATIS |
| 150 | `YPK TWR` | 126.300 | AM | 4 YPK | Pitt Meadows tower; mandatory frequency when closed |
| 151 | `YPK GND` | 123.800 | AM | 4 YPK | Pitt Meadows ground |
| 152 | `YPK ATIS` | 125.000 | AM | OFF (skip) | Pitt Meadows ATIS |
| 161 | `YNJ TWR` | 119.000 | AM | 5 YNJ | Langley tower; mandatory frequency when closed |
| 162 | `YNJ GND` | 121.900 | AM | 5 YNJ | Langley ground |
| 163 | `YNJ ATIS` | 124.500 | AM | OFF (skip) | Langley ATIS |
| 164 | `YXX TWR` | 119.400 | AM | 6 YXX | Abbotsford tower (inner); mandatory frequency when closed |
| 165 | `YXX TWR O` | 121.000 | AM | 6 YXX | Abbotsford tower (outer) |
| 166 | `YXX GND` | 121.800 | AM | 6 YXX | Abbotsford ground |
| 167 | `YXX ATIS` | 119.800 | AM | OFF (skip) | Abbotsford ATIS |
| 124 | `YHC TWR` | 118.400 | AM | 7 YHC | Harbour floatplane tower/ATF |
| 126 | `YHC CLR` | 125.350 | AM | 7 YHC | Harbour clearance |
| 127 | `HELIPORT` | 122.350 | AM | 7 YHC | Harbour heliport |
| 128 | `HELIJET 1` | 130.050 | AM | 7 YHC | Helijet ops |
| 129 | `HELIJET 2` | 131.250 | AM | 7 YHC | Helijet ops |
| 125 | `YHC ATIS` | 126.800 | AM | OFF (skip) | Harbour ATIS |

**About these airports:**

- **Boundary Bay (CZBB)**, Delta: one of Canada's busiest training airports, so expect a steady stream of student circuits. The inner tower covers the circuit and the outer tower aircraft arriving and leaving.
- **Pitt Meadows (CYPK)** and **Langley (CYNJ)**: flight schools and helicopters. When their towers close in the evening, the tower frequency becomes the mandatory frequency (MF), where pilots announce their own positions.
- **Abbotsford (CYXX)**: about 60 km east of downtown. From Vancouver you'll mainly hear aircraft in the air; the ground controller needs you to be nearby. Busiest in August during the Abbotsford Airshow.
- **Vancouver Harbour (CYHC)**: the same channels as the Harbour profile, so the airport set is complete.

**Tips (other airports):**

- Tower hours vary by airport and season, and listings disagree. Expect the towers to be open roughly from early morning to late evening local time.
- Check the ATIS by hand to hear which runway is in use.
- Frequencies come from published listings (SkyVector, AirNav, canairradio.ca), which mostly agree. NAV CANADA's Canada Flight Supplement is the official source, if you want to double-check.

## Finding unlisted frequencies

Some local operators, the False Creek ferries among them, don't publish their frequencies.

- **Frequency copy (F + 4):** stand near someone transmitting on a handheld and press **F + 4**. The radio finds the frequency and any CTCSS/DCS tone, and you can save it to a channel. It only works at close range.
- **Spectrum analyzer (F + 5):** shows activity across a band. Centre it on **156.500** for marine VHF, or **462.6375** / **467.6375** for FRS/GMRS, and watch for spikes.
- **Licence records:** business radio licences in Canada are public. Search the company name in ISED's [Spectrum Management System][ised-sms].
- **RadioReference:** the [BC Ferries][rr-bcf] page is an example of a community-maintained listing.

## Sources

- **Marine:** [CPS West Coast VHF channel list][cps-vhf], [Coast Guard RAMN 2026][ramn-p2] (VTS sectors and broadcasts)
- **Air:** [RadioReference CYVR][rr-yvr] (updated August 2026), [SkyVector CYHC][sv-cyhc], [SkyVector CYVR][sv-cyvr], [canairradio.ca][canair]; other airports: [SkyVector CZBB][sv-czbb], [AirNav CYPK][an-cypk], [SkyVector CYNJ][sv-cynj], [AirNav CYXX][an-cyxx]
- **BC Ferries:** [RadioReference BC Ferries][rr-bcf] (updated July 2025), [VE7NA scanning list][ve7na]
- **FRS/GMRS:** [VE7NA scanning list][ve7na]
- **Firmware:** [F4HWN for UV-K1 / UV-K5 V3][fw]

[cps-vhf]: https://vpsboat.org/vhf_channels.pdf
[ramn-p2]: https://www.canada.ca/en/canadian-coast-guard/corporate/publications/radio-aids-marine-navigation/facilities-information.html
[sv-cyhc]: https://skyvector.com/airport/CYHC/Vancouver-Harbour-Airport
[sv-cyvr]: https://skyvector.com/airport/CYVR/Vancouver-International-Airport
[canair]: https://canairradio.ca/bc.html
[sv-czbb]: https://skyvector.com/airport/CZBB/Vancouver-Boundary-Bay-Airport
[an-cypk]: https://www.airnav.com/airport/CYPK
[sv-cynj]: https://skyvector.com/airport/CYNJ/Langley-Regional-Airport
[an-cyxx]: https://airnav.com/airport/CYXX
[rr-bcf]: https://www.radioreference.com/db/aid/6027
[rr-yvr]: https://www.radioreference.com/db/aid/2548
[ve7na]: https://ve7na.ca/wp-content/uploads/2024/01/Scanning-Frequencies-1.pdf
[ised-sms]: https://sms-sgs.ic.gc.ca/
[fw]: https://github.com/armel/uv-k1-k5v3-firmware-custom
