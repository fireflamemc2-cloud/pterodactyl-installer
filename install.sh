#!/bin/bash

RAW_URL="https://raw.githubusercontent.""com/fireflamemc2-cloud/pterodactyl-installer/main/pterodactyl-installer.py"

curl -sL "$RAW_URL" -o /tmp/pterodactyl-installer.py
python3 /tmp/pterodactyl-installer.py < /dev/tty
rm -f /tmp/pterodactyl-installer.py
