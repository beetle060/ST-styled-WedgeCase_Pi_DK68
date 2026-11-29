#!/bin/bash
TARGET_DIR="/h/.system"
SERVICE_NAME="gpiokeys.service"
SCRIPT_NAME="gpiokeys.py"
VENV_PATH="$TARGET_DIR/venv"

if [ "$EUID" -ne 0 ]; then echo "Please run as root (sudo)"; exit 1; fi
cd "$(dirname "$0")"

echo "Installing system dependencies..."
apt update && apt install -y python3-dev python3-venv libevdev-dev gcc

mkdir -p "$TARGET_DIR"
cp "$SCRIPT_NAME" "$TARGET_DIR/"
cp "$SERVICE_NAME" "/etc/systemd/system/"

python3 -m venv "$VENV_PATH"
"$VENV_PATH/bin/pip" install python-uinput gpiozero rpi-lgpio evdev psutil

modprobe uinput
grep -q "uinput" /etc/modules || echo "uinput" >> /etc/modules

systemctl daemon-reload
systemctl enable "$SERVICE_NAME"
systemctl restart "$SERVICE_NAME"
echo "BeePi GPIO Installation successful!"

