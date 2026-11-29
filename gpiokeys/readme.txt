================================================
   BeePi GPIO Key Emulation for Atari
================================================

This package allows you to use physical buttons connected to the 
Raspberry Pi GPIO pins to trigger specific Atari functions in 
BeePi (Hatari/Aranym).

PREPARATION: Accessing the Linux Terminal
-----------------------------------------
Since BeePi boots directly into the Atari emulation, you need to 
exit to the Linux Host system first:

1. Right-click on the Atari Desktop.
2. Choose '/Tools/Quit to host'.
3. Log in using the default credentials (if not changed):
   - Username: pi
   - Password: beepi
4. Once logged in, follow the installation steps below.
5. To restart the emulation, type "exit" or "sudo reboot".

INSTALLATION:
-------------
1. Copy the "gpiokeys" folder onto a USB stick.
2. Plug the USB stick into your Raspberry Pi.
3. Exit to the Linux Host system (see "Preparation" above).
4. Copy the folder from the USB stick to your home directory:
   cp -r /media/usb0/gpiokeys /home/pi/
5. Enter the folder and run the installer:
   cd /home/pi/gpiokeys
   chmod +x *.sh
   sudo ./install_gpiokeys.sh
   (Note: Internet connection required for the first install!)

GPIO PIN MAPPING (BCM vs. Physical Pin):
----------------------------------------
Function (Atari) | Key (PC)     | GPIO (BCM) | Pin | Note
-----------------|--------------|------------|-----|---------
Main Menu        | AltGr + F12  | GPIO 17    | 11  | 
Floppy Dialog    | AltGr + D    | GPIO 22    | 15  | Hatari only
Atari UNDO       | ScrollL./F12 | GPIO 23    | 16  | 
Atari HELP       | PrintScreen  | GPIO 24    | 18  | 
Turbo Mode       | AltGr + X    | GPIO 25    | 22  | Hatari only
Warm Reset       | AltGr + R    | GPIO 08    | 24  | Hold SHIFT!

IMPORTANT NOTES:
----------------
- SMART DETECTION: GPIO 22 and 25 are automatically disabled when 
  Aranym is running to prevent accidental text input ('d' or 'x'). 
  They work fully in Hatari.
- RESET SAFETY: The Warm Reset (GPIO 8) only triggers if you hold 
  down the physical SHIFT key on your keyboard while pressing the button.
- WIRING: Connect buttons between the GPIO pin and any Ground (GND) pin.
================================================


