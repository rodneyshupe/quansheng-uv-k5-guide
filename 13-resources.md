# 13 · Resources

> Links were current as of late 2026. Projects move: if a link is dead, search GitHub for the project name.

## Firmware projects
| Project | Link |
|---------|------|
| F4HWN (Armel) | <https://github.com/armel/uv-k5-firmware-custom> |
| F4HWN for UV-K5 V3 / UV-K1 | <https://github.com/armel/uv-k1-k5v3-firmware-custom> (see its [wiki](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki)) |
| UV Studio (V3 backups, Multiboot, apps) | <https://armel.github.io/uvstudio/> |
| Egzumer | <https://github.com/egzumer/uv-k5-firmware-custom> |
| Egzumer web tools (flasher, EEPROM tools) | <https://egzumer.github.io/uvtools/> |
| DualTachyon (open-source base) | <https://github.com/DualTachyon/uv-k5-firmware> |
| OneOfEleven | <https://github.com/OneOfEleven/uv-k5-firmware-custom> |
| fagci | <https://github.com/fagci> |
| losehu (Si4732 support) | <https://github.com/losehu/uv-k5-firmware-custom> |
| k5prog (SQ5BPF) | <https://github.com/sq5bpf/k5prog> |
| Hardware/firmware wiki & links | <https://github.com/ludwich66/Quansheng_UV-K5_Wiki> |

## Programming
| Tool | Link |
|------|------|
| CHIRP | <https://chirpmyradio.com> |
| RepeaterBook | <https://www.repeaterbook.com> |
| RadioReference (scanner frequency database) | <https://www.radioreference.com> |
| ISED Spectrum Management System (Canadian radio licences) | <https://sms-sgs.ic.gc.ca> |

## Airband
| Resource | Link |
|----------|------|
| AirNav (US airport frequencies) | <https://www.airnav.com> |
| SkyVector (charts) | <https://skyvector.com> |
| LiveATC (compare what you hear) | <https://www.liveatc.net> |
| NAV CANADA (CFS) | <https://www.navcanada.ca> |
| Flightradar24 / ADS-B Exchange (see the aircraft you're hearing) | <https://www.flightradar24.com> / <https://globe.adsbexchange.com> |

## Marine
| Resource | Link |
|----------|------|
| USCG Marine VHF channels | <https://www.navcen.uscg.gov> (Marine Telecommunications) |
| MarineTraffic (see the ships you're hearing) | <https://www.marinetraffic.com> |
| Canadian Coast Guard radio aids (RAMN) | <https://www.ccg-gcc.gc.ca> |

## Ham radio
| Resource | Link |
|----------|------|
| HamStudy | <https://hamstudy.org> |
| ARRL: getting licensed | <https://www.arrl.org/getting-licensed> |
| Find an exam session (US) | <https://hamstudy.org/sessions> / <https://www.arrl.org/find-an-amateur-radio-license-exam-session> |
| FCC CORES (FRN) | <https://apps.fcc.gov/cores> |
| Radio Amateurs of Canada | <https://www.rac.ca> |
| ISED amateur radio (Canada) | <https://ised-isde.canada.ca> (search "amateur radio") |

## Shortwave
| Resource | Link |
|----------|------|
| Short-wave.info (schedules) | <https://www.short-wave.info> |
| SWLing Post | <https://swling.com/blog> |
| WebSDR | <http://websdr.org> |
| KiwiSDR map | <http://rx.linkfanel.net> |
| RTL-SDR Blog | <https://www.rtl-sdr.com> |

## Communities
- **Reddit:** r/amateurradio, r/HamRadio, r/shortwave, r/RTLSDR, r/scanner, r/QuanshengUVK5 (check it's active)
- **Facebook:** "Quansheng UV-K5 Hacking" and similar groups (very active for firmware news)
- **Telegram/Discord:** linked from the firmware project READMEs
- **YouTube:** search "UV-K5 F4HWN", "UV-K5 firmware flash", "UV-K5 Si4732 mod"

## Notes for this repo
Suggested folders to add as you go:
```
backups/      # calibration + EEPROM dumps (only useful for your own radio)
firmware/     # stock .bin + firmware you've used, with versions
chirp/        # .img and .csv channel files
mods/         # photos and notes of hardware mods
```

### Building the PDF and EPUB

The `Makefile` turns these Markdown pages into the full guide, the Vancouver reference sheet and the Vancouver monitoring guide, as PDF and EPUB, in `dist/`. It needs [pandoc](https://pandoc.org) 3.x and [Typst](https://typst.app):

```
brew install pandoc typst   # macOS
make                        # build everything into dist/
make clean                  # remove build/ and dist/
```

`scripts/prepare.py` rewrites links between chapters so they work inside one PDF or EPUB. Links to repo files such as the CSV point to GitHub instead. `scripts/check_links.py` fails the build if an internal link has no target.

On GitHub, the **Build PDF and EPUB** action runs on every push and keeps the files as a workflow artifact. To publish a release with the four files attached, push a version tag:

```
git tag v1.0
git push origin v1.0
```

