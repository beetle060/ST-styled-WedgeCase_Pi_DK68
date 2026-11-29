#!/bin/bash
TARGET_DIR="/h/.system"
SERVICE_NAME="gpiokeys.service"
SCRIPT_NAME="gpiokeys.py"
VENV_PATH="$TARGET_DIR/venv"

echo "--- BeePi GPIO Key Uninstaller ---"

if [ "$EUID" -ne 0 ]; then echo "Please run as root (sudo)"; exit 1; fi

# 1. Stop and remove service
systemctl stop "$SERVICE_NAME" 2>/dev/null
systemctl disable "$SERVICE_NAME" 2>/dev/null
rm -f "/etc/systemd/system/$SERVICE_NAME"
systemctl daemon-reload

# 2. Delete venv and script (removes all isolated python dependencies)
rm -rf "$VENV_PATH"
rm -f "$TARGET_DIR/$SCRIPT_NAME"

echo "Cleanup complete. Script and dependencies removed."
echo "Note: The directory $TARGET_DIR was not deleted."
echo "You may run 'sudo apt autoremove' to clean up system libraries."

