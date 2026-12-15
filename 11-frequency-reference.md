# 11 · Frequency Quick Reference

> North America focused. **Add your local airport, repeaters and marine channels** to the "Local" section.

## Quick table

| Use | Frequency (MHz) | Mode | Notes |
|-----|-----------------|------|-------|
| **Air: emergency/guard** | 121.500 | AM | |
| Air: air-to-air | 122.750 / 123.450 | AM | |
| Air: UNICOM (common) | 122.700 / 122.800 / 123.000 | AM | Varies by airport |
| Air: military UHF guard | 243.000 | AM | Custom firmware |
| **Marine Ch 16** | 156.800 | FM-W | Distress/calling |
| Marine Ch 9 | 156.450 | FM-W | Calling |
| Marine Ch 13 | 156.650 | FM-W | Bridge-to-bridge (US; not used in Canada) |
| Marine Ch 22A | 157.100 | FM-W | USCG liaison (Canada: CCG) |
| Marine Ch 6 | 156.300 | FM-W | Safety |
| Marine Ch 68/69/71/72/78A | 156.425 / 156.475 / 156.575 / 156.625 / 156.925 | FM-W | Recreational |
| **Weather WX1–7** | 162.550 / .400 / .475 / .425 / .450 / .500 / .525 | FM | NOAA / Environment Canada |
| **2 m simplex calling** | 146.520 | FM | Ham, licence required to TX |
| **70 cm simplex calling** | 446.000 | FM | Ham, licence required to TX |
| 2 m APRS (NA) | 144.390 | FM | Data bursts |
| ISS voice downlink | 145.800 | FM | When school contacts are scheduled |
| ISS APRS / repeater | 145.825 | FM | |
| SO-50 satellite downlink | 436.795 | FM | Doppler: ±10 kHz |
| WWV / WWVH | 5.000 / 10.000 / 15.000 | AM | HF: weak on UV-K5 |
| CHU (Canada) | 3.330 / 7.850 / 14.670 | AM/USB | HF: weak on UV-K5 |

## Local: Vancouver, BC (downtown)

> Gathered Dec 2026 from SkyVector, canairradio.ca, RepeaterBook, the Canadian Power & Sail Squadrons' West Coast VHF list and the Canadian Coast Guard's *Radio Aids to Marine Navigation 2026* (links under [Sources](#sources)). Third-party listings go out of date. **Check them against the current Canada Flight Supplement, RepeaterBook and RAMN before you rely on them.** Everything here except the ham repeaters is **receive only**.
>
> **Weatheradio Canada has been shut down** (ECCC decommissioned it in March 2026). The WX channels below now carry the **Coast Guard Continuous Marine Broadcast** (marine forecasts and warnings) instead.

### Airport: CYVR Vancouver International (~10 km SW)
| Service | Freq | Notes |
|---------|------|-------|
| ATIS | 124.600 | |
| Clearance | 121.400 | |
| Ground | 121.700 / 127.150 | South / North |
| Tower | 118.700 / 119.550 | South / North; 125.650 VFR |
| Arrival | 128.600 / 133.100 | Outer / Inner |
| Departure | 132.300 / 126.125 | South / North |
| Terminal (TRSA) | 125.200 | VFR traffic in the YVR terminal area |
| Center (overhead) | 133.700 / 134.400 / 134.800 / 125.950 | Vancouver Centre S / N / W / E |
| Pacific Radio FIC | 123.150 | Flight information |

### Airport: CYHC Vancouver Harbour float-plane base (Coal Harbour, ~2 km N)
Probably the busiest traffic you'll hear downtown: Harbour Air and Seair floatplanes, plus Helijet.

| Service | Freq | Notes |
|---------|------|-------|
| Tower | 118.400 | About 14–01Z (or ½ hr after sunset). Also the traffic freq (ATF) when the tower is closed |
| ATIS | 126.800 | Tower hours only |
| Clearance | 125.350 | Only if ATIS says so |
| Harbour heliport | 122.350 | Helijet, beside Waterfront Station |
| Helijet ops | 130.050 / 131.250 | Company |

Others nearby: **CZBB Boundary Bay** Tower 118.100, Ground 124.300, ATIS 125.500. **CYPK Pitt Meadows** Tower 126.300, Ground 123.800, ATIS 125.000.

### Repeaters (2 m / 70 cm FM; licence needed to TX)
| Callsign | Output | Offset | Tone | Location |
|----------|--------|--------|------|----------|
| VE7RPT | 146.940 | −0.6 | 136.5 | Mt Seymour. Main Metro Vancouver repeater and regional check-in freq; AllStar/IRLP |
| VE7RPT | 443.525 | +5 | none listed | Mt Seymour, linked to 146.94 |
| VE7RHS | 145.270 | −0.6 | 100.0 | UBC (Walter Gage). EchoLink/IRLP |
| VE7RVF | 145.450 | −0.6 | 100.0 | Mt Fromme |
| VE7RBY | 145.350 | −0.6 | 127.3 | Mt Seymour |
| VE7ROX | 145.150 | −0.6 | 88.5 | Burnaby, Capitol Hill. IRLP |
| VE7RMD | 147.140 | +0.6 | 79.7 | Richmond. EchoLink |
| VE7RPS | 442.225 | +5 | 107.2 | Vancouver. EchoLink/IRLP |
| VA7DTR | 444.650 | +5 | 100.0 | Vancouver Chinatown, close to downtown |
| VE7RVU | 443.725 | +5 | 88.5 | Vancouver |

Simplex: 146.520 (2 m call), 446.000 (70 cm call). On RepeaterBook, VE7RHS 70 cm (441.975) has no tone listed.

### Marine (Burrard Inlet / English Bay / Vancouver Harbour)

Channel uses come from the CPS Pacific Mainland District [*Canadian West Coast Suggested VHF/FM Marine Channels*][cps-vhf] (Feb 2012). Where that list and the current [RAMN 2026][ramn-p2] disagree, RAMN wins. **Freq** is what you hear (the coast-station side for duplex channels).

**Best channels to scan from downtown**

| Ch | Freq | Use |
|----|------|-----|
| 16 | 156.800 | Distress and calling |
| 12 | 156.600 | **Vancouver Harbour ship movement**: Victoria Traffic VTS Sector 3 (Burrard Inlet and Howe Sound), harbour patrol, Second Narrows rail bridge |
| 11 | 156.550 | Victoria Traffic VTS Sector 1 (Strait of Georgia, Victoria to Ballenas) |
| 74 | 156.725 | Victoria Traffic VTS Sector 2 (Fraser River) |
| 71 | 156.575 | Victoria Traffic VTS Sector 4 (north of Ballenas / Merry Island) |
| 83A | 157.175 | Coast Guard working channel (CPS calls it the "preferred" CCG channel) |
| 22A | 157.100 | Coast Guard (CCG stations, not USCG as in the US) |
| 26 | 161.900 | Coast Guard / MCTS (duplex; ship side 157.300). Goes digital-only in 2030 |
| 84 | 161.825 | Coast Guard / MCTS (duplex; ship side 157.225). Goes digital-only in 2030 |
| 66A | 156.325 | Marinas (1 W, short range) |
| 68 / 69 / 73 | 156.425 / 156.475 / 156.675 | Pleasure-craft working channels |
| 9 | 156.450 | Intership/shipshore, pleasure and commercial |
| 6 | 156.300 | Intership safety |
| WX1 | 162.550 | CMB (Coast Guard marine broadcast) from Watts Point |
| WX3 | 162.475 | CMB from Bowen Island |
| 21B | 161.650 | CMB from Mount Parke |

**The rest of the West Coast list**

| Ch | Freq | Use |
|----|------|-----|
| 70 | 156.525 | DSC digital calling (no voice; data bursts only) |
| 7A / 10 / 18A / 63A / 65A | 156.350 / 156.500 / 156.900 / 156.175 / 156.275 | Towboat industry |
| 19A | 156.950 | Pacific Pilotage and Fisheries & Oceans |
| 67 | 156.375 | Fish farms; also pleasure craft |
| 78A / 79A | 156.925 / 156.975 | Fishing industry (79A also whale-watching) |
| 80A | 157.025 | Whale-watching industry |
| 8 / 72 / 87A / 88A | 156.400 / 156.625 / 157.375 / 157.425 | Intership only |
| 05A | 156.250 | Seattle Traffic (Juan de Fuca, Whidbey Is.) |
| 13 / 14 | 156.650 / 156.700 | Bridge-to-bridge: **not used in Canada**, but US ships near the border use them (in the CSV as memories 13 and 14) |
| 83B | 161.775 | Marine weather broadcast |
| 87B / 88B | 161.975 / 162.025 | AIS ship tracking (data, not voice) |
| 15A / 17 / 77 | 156.750 / 156.850 / 156.875 | Pilotage: docking and manoeuvring (low power) |
| 20 | 161.600 | Port operations (duplex; ship side 157.000) |
| 75 / 76 | 156.775 / 156.825 | Port operations (1 W) |
| 04A / 61A / 62A / 82A | 156.200 / 156.075 / 156.125 / 157.125 | Coast Guard only (04A is SAR) |
| 81A | 157.075 | Coast Guard anti-pollution |

Notes on the CPS list:
- Its WX labels are from 2012. It shows WX2 (162.400) as Environment Canada Weatheradio, which [has since shut down][weatheradio]. It shows WX3 and WX4 as US NOAA, but RAMN 2026 now lists WX3 as a Coast Guard CMB from Bowen Island. You may still pick up NOAA from Washington State on WX1–WX4.
- It prints the 80A ship-side frequency as 147.025. That's a typo for 157.025 (80A is simplex).
- Everything above is **receive only** on the UV-K5. It isn't type-approved for marine use, and transmitting needs a ROC-M operator certificate.

**Coming change: digital-only channels from 2030.** Starting January 1, 2030, Canada moves marine channels **24, 25, 26, 84, 85 and 86** to digital use only, as part of the switch to the VHF Data Exchange System ([Transport Canada SSB 16/2025][tc-vdes]). After that the UV-K5 won't hear voice on them, so memories 26 and 84 in the CSV will go quiet. Some marine radios already drop these channels unless they're set to Canadian channel mode.

Note: police, fire and ambulance in Metro Vancouver (E-Comm) are encrypted digital P25. The UV-K5 can't receive them.

### Sources

- Marine: [CPS Pacific Mainland District, *Canadian West Coast Suggested VHF/FM Marine Channels* (2012)][cps-vhf]; [CCG *Radio Aids to Marine Navigation 2026*, Part 2: facilities][ramn-p2]; [RAMN 2026: vessel traffic services][ramn-vts]; [Transport Canada SSB 16/2025: VHF channels and the VDES transition][tc-vdes]
- Weather: [Weatheradio Canada (out of service)][weatheradio]; [Weatheradio BC network][weatheradio-bc]
- Aviation: [SkyVector CYHC][sv-cyhc]; [SkyVector CYVR][sv-cyvr]; [AirNav CYVR][airnav-cyvr]; [canairradio.ca BC frequencies][canair] (last updated 2019)
- Repeaters: [RepeaterBook BC 2 m][rb-2m]; [RepeaterBook BC 70 cm][rb-70]; [RepeaterBook VE7RPT][rb-rpt]; [YARA Vancouver repeater list (archive)][yara]

[cps-vhf]: https://vpsboat.org/vhf_channels.pdf
[ramn-p2]: https://www.canada.ca/en/canadian-coast-guard/corporate/publications/radio-aids-marine-navigation/facilities-information.html
[ramn-vts]: https://www.canada.ca/en/canadian-coast-guard/corporate/publications/radio-aids-marine-navigation/vessel-traffic-services.html
[tc-vdes]: https://tc.canada.ca/en/marine-transportation/marine-safety/ship-safety-bulletins/2025-vhf-marine-radio-channel-requirements-during-vhf-data-exchange-system-transition-ssb-no-16-2025
[weatheradio]: https://www.canada.ca/en/environment-climate-change/services/weatheradio.html
[weatheradio-bc]: https://www.canada.ca/en/environment-climate-change/services/weatheradio/find-your-network/british-columbia.html
[sv-cyhc]: https://skyvector.com/airport/CYHC/Vancouver-Harbour-Airport
[sv-cyvr]: https://skyvector.com/airport/CYVR/Vancouver-International-Airport
[airnav-cyvr]: https://airnav.com/airport/CYVR
[canair]: https://canairradio.ca/bc.html
[rb-2m]: https://www.repeaterbook.com/repeaters/Display_SS.php?band=4&state_id=CA02
[rb-70]: https://www.repeaterbook.com/repeaters/Display_SS.php?band=16&state_id=CA02
[rb-rpt]: https://www.repeaterbook.com/repeaters/details.php?ID=223&state_id=CA02
[yara]: https://www.yara.ca/archives/BC%20Repeaters/vancouver.pdf

## CHIRP CSV templates

Save as `.csv` and open in CHIRP (`File → Open`), then copy/paste the rows into your radio's tab.

### Airband example
```csv
Location,Name,Frequency,Duplex,Offset,Tone,rToneFreq,cToneFreq,DtcsCode,DtcsPolarity,Mode,TStep,Skip,Comment
1,GUARD,121.500000,,0.000000,,88.5,88.5,023,NN,AM,25.00,,Emergency
2,A2A,122.750000,,0.000000,,88.5,88.5,023,NN,AM,25.00,,Air-to-air
```

### Marine example
```csv
Location,Name,Frequency,Duplex,Offset,Tone,rToneFreq,cToneFreq,DtcsCode,DtcsPolarity,Mode,TStep,Skip,Comment
1,CH16,156.800000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Distress/calling
2,CH09,156.450000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Calling
3,CH13,156.650000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Bridge-to-bridge
4,CH22A,157.100000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Coast Guard
5,WX1,162.550000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Weather
```

> **Receive-only channels:** these templates leave Duplex blank. Some CHIRP drivers accept `Duplex = off` to mark a channel receive-only, but the F4HWN UV-K5 driver doesn't, so a row with `off` may be rejected on import. Instead, after pasting, select every non-ham channel, open **Properties** and turn **TX Lock** on. Then check one channel on the radio before you rely on it.

### Ham repeater example
```csv
Location,Name,Frequency,Duplex,Offset,Tone,rToneFreq,cToneFreq,DtcsCode,DtcsPolarity,Mode,TStep,Skip,Comment
1,CALL2M,146.520000,,0.000000,,88.5,88.5,023,NN,FM,5.00,,2m simplex call
2,RPT1,146.940000,-,0.600000,Tone,100.0,100.0,023,NN,FM,5.00,,Example repeater
```

### Vancouver local example

**Full list:** [chirp/vancouver-bc.csv](chirp/vancouver-bc.csv) has 99 channels:

| Memories | Contents |
|---|---|
| 1–88 | Marine. **Memory number = channel number** (4 = 04A, 21 = 21B, 22 = 22A, 83 = 83A), so you can type the channel straight in on the keypad |
| 91–95 | Weather and Coast Guard marine broadcasts: WX1–WX4 (91–94), 83B (95) |
| 101–117 | Ham repeaters, simplex, APRS, ISS, SO-50 |
| 121–153 | Air (AM) |

Below is a shorter starter set.

> Like the templates above, these rows leave Duplex blank. Turn on **TX Lock** for the marine and air channels after you import (see the note under the marine example).

```csv
Location,Name,Frequency,Duplex,Offset,Tone,rToneFreq,cToneFreq,DtcsCode,DtcsPolarity,Mode,TStep,Skip,Comment
11,CH11 VTS,156.550000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Victoria Traffic Georgia St
12,CH12 VTS,156.600000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Vancouver Harbour traffic
16,CH16,156.800000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Distress/calling
21,CH21B CMB,161.650000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,CG marine bcast Mt Parke
22,CH22A CG,157.100000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Coast Guard
26,CH26 CG,161.900000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,MCTS coast side
66,CH66A,156.325000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Marinas 1W
68,CH68,156.425000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Pleasure craft
74,CH74 VTS,156.725000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Victoria Traffic Fraser R
83,CH83A CG,157.175000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,Coast Guard working
91,WX1 CMB,162.550000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,CG marine bcast Watts Pt
93,WX3 CMB,162.475000,,0.000000,,88.5,88.5,023,NN,FM,25.00,,CG marine bcast Bowen Is
101,VE7RPT,146.940000,-,0.600000,Tone,136.5,136.5,023,NN,FM,5.00,,Mt Seymour
103,VE7RHS,145.270000,-,0.600000,Tone,100.0,100.0,023,NN,FM,5.00,,UBC
105,VE7RVF,145.450000,-,0.600000,Tone,100.0,100.0,023,NN,FM,5.00,,Mt Fromme
110,VA7DTR,444.650000,+,5.000000,Tone,100.0,100.0,023,NN,FM,12.50,,Chinatown
112,CALL 2M,146.520000,,0.000000,,88.5,88.5,023,NN,FM,5.00,,2m simplex call
113,CALL 70CM,446.000000,,0.000000,,88.5,88.5,023,NN,FM,12.50,,70cm simplex call
121,GUARD,121.500000,,0.000000,,88.5,88.5,023,NN,AM,25.00,,Air emergency
124,YHC TWR,118.400000,,0.000000,,88.5,88.5,023,NN,AM,25.00,,Harbour floatplane twr/ATF
125,YHC ATIS,126.800000,,0.000000,,88.5,88.5,023,NN,AM,25.00,,Harbour ATIS
127,HELIPORT,122.350000,,0.000000,,88.5,88.5,023,NN,AM,25.00,,Harbour heliport
130,YVR ATIS,124.600000,,0.000000,,88.5,88.5,023,NN,AM,25.00,,YVR ATIS
134,YVR TWR S,118.700000,,0.000000,,88.5,88.5,023,NN,AM,25.00,,YVR tower south
135,YVR TWR N,119.550000,,0.000000,,88.5,88.5,023,NN,AM,25.00,,YVR tower north
137,YVR ARR O,128.600000,,0.000000,,88.5,88.5,023,NN,AM,25.00,,YVR arrival outer
139,YVR DEP S,132.300000,,0.000000,,88.5,88.5,023,NN,AM,25.00,,YVR departure south
```
