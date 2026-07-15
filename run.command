#!/bin/bash
# Move to the directory where this script is located
cd "$(dirname "$0")"

# Automatically resize the Terminal window to 45 rows by 120 columns
printf '\e[8;45;120t'
sleep 0.5 # Give the terminal a split second to resize

# Run the python script
python3 bulok.py

# Keep the terminal open until the user presses a key
echo ""
echo "[Program finished. Press any key to close this window.]"
read -n 1 -s

# (Terminal will stay open based on your macOS Terminal preferences)
