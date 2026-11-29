#!/usr/bin/env python3
# BeePi GPIO keys - extended version
#
# Six buttons on the GPIO pins send key combinations to the running
# emulator via a virtual keyboard (uinput). The mapping depends on which
# emulator is running: ARAnyM, Hatari, Atari800 or Altirra.
#
# Additionally: hold MENU for 2 seconds = back to ARAnyM (needs beepi-switch
# from the BeePi 8-bit Expansion Pack; without it a long press does nothing)
#
# Buttons: between GPIO pin and GND (internal pull-up).

import os
import subprocess
import time

import evdev
import psutil
import uinput
from gpiozero import Button
from signal import pause

# --- GPIO pins (BCM) ---------------------------------------------------------
PIN_MENU, PIN_DISK, PIN_UNDO, PIN_HELP, PIN_TURBO, PIN_RESET = 17, 22, 23, 24, 25, 8
HOLD_SECONDS = 2.0          # hold MENU this long -> back to ARAnyM

K = uinput
# --- Key mapping per emulator ------------------------------------------------
# None = button does nothing in this emulator
KEYMAP = {
    "aranym": {
        "menu":  [K.KEY_RIGHTALT, K.KEY_F12],
        "disk":  None,                          # would type a 'd' in ARAnyM
        "undo":  [K.KEY_SCROLLLOCK, K.KEY_F12],
        "help":  [K.KEY_SYSRQ],
        "turbo": None,                          # would type an 'x' in ARAnyM
        "reset": [K.KEY_RIGHTALT, K.KEY_R],
    },
    "hatari": {
        "menu":  [K.KEY_RIGHTALT, K.KEY_F12],
        "disk":  [K.KEY_RIGHTALT, K.KEY_D],
        "undo":  [K.KEY_SCROLLLOCK, K.KEY_F12],
        "help":  [K.KEY_SYSRQ],
        "turbo": [K.KEY_RIGHTALT, K.KEY_X],
        "reset": [K.KEY_RIGHTALT, K.KEY_R],
    },
    "atari800": {
        "menu":  [K.KEY_F1],                    # Atari800 settings menu
        "disk":  [K.KEY_LEFTALT, K.KEY_D],      # disk management
        "undo":  None,                          # no UNDO on 8-bit Ataris
        "help":  [K.KEY_F6],                    # XL/XE HELP key
        "turbo": [K.KEY_F12],                   # turbo on/off
        "reset": [K.KEY_F5],                    # warm reset
    },
    "altirra": {
        # TO CHECK on the Pi - AltirraSDL shortcuts are not documented yet
        "menu":  None,
        "disk":  None,
        "undo":  None,
        "help":  None,
        "turbo": None,
        "reset": [K.KEY_F5],                    # warm reset (Altirra default)
    },
}

# All keys that may be sent must be registered with the virtual device
ALL_KEYS = sorted({k for m in KEYMAP.values() for combo in m.values() if combo for k in combo})
device = uinput.Device(ALL_KEYS, name="beepi-gpiokeys")


def active_emulator():
    """Name of the running emulator: aranym, hatari, atari800, altirra or None."""
    try:
        for p in psutil.process_iter(attrs=["name", "cmdline"]):
            name = (p.info["name"] or "").lower()
            cmd = " ".join(p.info["cmdline"] or []).lower()
            if name.startswith("hatari"):
                return "hatari"
            if name == "atari800":
                return "atari800"
            if "altirrasdl" in name or "altirrasdl" in cmd:
                return "altirra"
            if name.startswith("aranym"):
                return "aranym"
    except Exception:
        pass
    return None


def shift_pressed():
    """True if a SHIFT key is held on a real keyboard."""
    for path in evdev.list_devices():
        try:
            with evdev.InputDevice(path) as dev:
                if dev.name == "beepi-gpiokeys":
                    continue
                active = dev.active_keys()
                if evdev.ecodes.KEY_LEFTSHIFT in active or evdev.ecodes.KEY_RIGHTSHIFT in active:
                    return True
        except Exception:
            pass
    return False


def send(combo):
    if not combo:
        return
    if len(combo) == 1:
        device.emit_click(combo[0])
        return
    for k in combo:
        device.emit(k, 1)
        time.sleep(0.05)
    for k in reversed(combo):
        time.sleep(0.05)
        device.emit(k, 0)


def action(name):
    emu = active_emulator()
    if emu is None:
        return
    send(KEYMAP[emu].get(name))


# --- MENU: short press = menu, long press = back to ARAnyM -------------------
menu_state = {"held": False}


def menu_pressed():
    menu_state["held"] = False


SWITCH = "/usr/local/bin/beepi-switch"   # from the BeePi 8-bit Expansion Pack


def menu_held():
    menu_state["held"] = True
    if not os.path.exists(SWITCH):
        return   # without the expansion pack a long press does nothing
    if active_emulator() in ("hatari", "atari800", "altirra"):
        # deliberate long press: also ends Hatari; ARAnyM is never killed here
        time.sleep(0.5)  # give the emulator a moment to finish pending writes
        subprocess.run([SWITCH, "--force", "home"], check=False)


def menu_released():
    if not menu_state["held"]:
        action("menu")


def reset_pressed():
    if shift_pressed():
        action("reset")


buttons = []

menu = Button(PIN_MENU, bounce_time=0.05, hold_time=HOLD_SECONDS)
menu.when_pressed = menu_pressed
menu.when_held = menu_held
menu.when_released = menu_released
buttons.append(menu)

for pin, name in ((PIN_DISK, "disk"), (PIN_UNDO, "undo"), (PIN_HELP, "help"), (PIN_TURBO, "turbo")):
    b = Button(pin, bounce_time=0.05)
    b.when_pressed = lambda name=name: action(name)
    buttons.append(b)

reset = Button(PIN_RESET, bounce_time=0.05)
reset.when_pressed = reset_pressed
buttons.append(reset)

pause()
