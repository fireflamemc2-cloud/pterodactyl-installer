#!/bin/bash

RAW_URL="https://raw.""https://githubusercontent.com"

curl -sL "$RAW_URL" -o /tmp/pterodactyl-installer.py
python3 /tmp/pterodactyl-installer.py < /dev/tty
rm -f /tmp/pterodactyl-installer.py
