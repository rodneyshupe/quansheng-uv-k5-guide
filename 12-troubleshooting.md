# 12 · Troubleshooting

## Cable / connection

| Symptom | Fix |
|---------|-----|
| CHIRP: "Radio did not respond" | Push the K-plug in **firmly** (it needs more force than you'd think). Turn the volume up. Check you picked the right port. |
| No serial port appears on macOS | `ls /dev/cu.*` before and after plugging in. Install the CH34x driver if needed. Try another USB port or a USB-A hub instead of a USB-C dongle. |
| Web flasher can't see the port | Use **Chrome or Edge** (Web Serial). Close CHIRP and anything else using the port. |
| PL2303 cable won't work | Replace it with a CH340/FTDI/CP2102 cable. |

## Flashing

| Symptom | Fix |
|---------|-----|
| Radio boots normally instead of flash mode | Hold PTT **before** and **while** turning on. Blank screen + flashlight = bootloader. |
| Flasher says "wrong bootloader/version" | The firmware may not match your **hardware revision** (see [04](04-custom-firmware.md#step-0-identify-your-hardware)). **Stop** and check. |
| Flash fails partway | Re-enter bootloader mode and flash again. The bootloader is protected, so this is almost always recoverable. |
| Blank screen after flashing | Re-enter bootloader mode and flash a known-good firmware (or stock). |
| Garbled menus / odd behaviour after switching firmware | Do a **factory reset** from the new firmware's menu. |
| S-meter wrong, low TX power, squelch odd | **Calibration lost/overwritten.** Restore it from your backup. |

## Reception

| Symptom | Fix |
|---------|-----|
| Airband sounds like hiss/garble | Set **Demodu to AM**. Turn on **AM fix** (custom firmware). Lower the squelch. |
| FM music heard on airband | Overload from FM broadcast stations. Use an FM band-stop filter, or move away from the tower. |
| Hear Ch16 but nothing else | Marine traffic is bursty. Try Ch13 / Ch16 near a busy port, or listen for longer. |
| Only hear one side of an airband conversation | Normal. Aircraft are high (long range); ground stations are low (short range). |
| Signals constantly breaking the squelch | Raise **SQL**. Check **R-CTCS/R-DCS is OFF** if you expect to hear everyone. |
| Can't hear a repeater user's replies | Check the offset direction/amount; check you're not in **Reverse** (F + 8). |
| Repeater doesn't respond to me | Wrong **TX tone** (T-CTCS), wrong offset, or too far. Try F + * tone scan while listening. |
| Weak reception overall | Antenna! Then height. Then check the antenna connector is tight. |

## Battery / power

| Symptom | Fix |
|---------|-----|
| Battery drains fast | Turn on battery saver; dim/shorten the backlight; turn off dual watch when you don't need it. |
| Battery % wrong (custom firmware) | Set the battery type/capacity in the menu; check calibration. |

## Where to ask for help
- The firmware's **GitHub Issues** page (search first!)
- Facebook / Reddit / Discord UV-K5 communities (see [13](13-resources.md))
