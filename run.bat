@echo off
:: Automatically resize the command prompt window
mode con: cols=120 lines=45

echo Preparing the artwork for Windows...
:: Windows requires a special package for terminal manipulation
pip install windows-curses --quiet

cls
:: Run the script
python bulok.py

echo.
echo [Program finished. Press any key to close this window.]
pause >nul
