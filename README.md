# ST-styled WedgeCase Pi DK68 – Atari ST-style Raspberry Pi case and GPIO keys

Case modifications and button scripts for running
**[BeePi](https://sites.google.com/site/beebox68k/beepi)** (by **Philippe Noble**,
[BeeBox68k](https://sites.google.com/site/beebox68k/home)) in an Atari ST-style
case with a built-in keyboard.

> This is an independent project, not part of BeePi and not supported by
> Philippe Noble. Questions: **xbeetle@gmail.com** or a GitHub issue.

The case is based on Philippe Noble's **ATAPI** case. The modifications here are
by **beetle060**:

- additional row of function buttons (MENU, DISK, UNDO, HELP, TURBO, RESET)
  with Cherry MX switches
- adapted for the **Dierya DK68** keyboard
- variants for the Raspberry Pi 5 and for a **MiSTer Pi** FPGA board

## Contents

| Folder | |
|---|---|
| `stl/` | 3D print files of the modified case parts |
| `gpiokeys/` | service that turns the buttons on the GPIO pins into emulator hotkeys |

## gpiokeys

Six buttons between a GPIO pin and GND send key combinations to the running
emulator (ARAnyM, Hatari, Atari800, AltirraSDL) through a virtual keyboard.
DISK and TURBO are disabled in ARAnyM, RESET only works while SHIFT is held.

| Button | GPIO (BCM) | Pin |
|---|---|---|
| MENU  | 17 | 11 |
| DISK  | 22 | 15 |
| UNDO  | 23 | 16 |
| HELP  | 24 | 18 |
| TURBO | 25 | 22 |
| RESET | 8  | 24 |

Holding **MENU for 2 seconds** returns to ARAnyM from Hatari, Atari800 or
Altirra. This needs `emu-switch` from the
[A8 Expansion Pack](https://github.com/beetle060/a8-expansion);
without it a long press simply does nothing.

Installation on the BeePi (internet access needed):

```bash
git clone https://github.com/beetle060/ST-styled-WedgeCase_Pi_DK68.git
cd ST-styled-WedgeCase_Pi_DK68/gpiokeys
sudo ./install_gpiokeys.sh
```

The key mapping per emulator is at the top of `/h/.system/gpiokeys.py`
(`KEYMAP`); after a change: `sudo systemctl restart gpiokeys`.
Details: [gpiokeys/readme.txt](gpiokeys/readme.txt),
[gpiokeys/liesmich.txt](gpiokeys/liesmich.txt).

## Licence

The case is derived from Philippe Noble's **ATAPI** design and published here
with his kind permission. Like the original, the **STL files** are licensed under
**[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)** –
see [stl/LICENSE.md](stl/LICENSE.md) for the attribution to use when sharing or remixing.

The **gpiokeys** scripts are licensed under the **MIT License** – see
[gpiokeys/LICENSE](gpiokeys/LICENSE).

## Authors

- **beetle060** (xbeetle@gmail.com) – case mods, gpiokeys, testing on real hardware
- **Claude** (Anthropic) – co-author of gpiokeys v2 (per-emulator mapping, long press)
- Case based on **ATAPI** by **Philippe Noble**
