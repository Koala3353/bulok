# Bulok

> **bulok** (Filipino) -- rotten, decayed. Used colloquially to describe something that has gone bad, whether food or systems.

An algorithmic ASCII art piece exploring the commodification of our food systems. 

## Artist Statement

An apple is a classic symbol of temptation. This project uses that symbol to mirror the greed driving modern capitalism: profit-seeking that inflates prices until basic necessities become hard to afford.

The medium is live, algorithmic ASCII art rendered inside a terminal. As the script runs, it rots the apple, replacing its organic texture with financial symbols (`₱`, `$`, `%`) and blank space. That decay is the argument: unchecked financial extraction consumes and corrupts the food systems we depend on.

The apple's organic warmth against the terminal's cold, analytical environment is the point. A terminal is the language of corporate efficiency; using it to render decay shows how spreadsheets and algorithms degrade the physical world they describe.

I'm a second-year Management Engineering student who has coded since childhood. This project bridges those two things, code and food, to critique the corporate systems I'm learning to optimize.

— **Keene Brigado**

## Prerequisites

This artwork runs on **Python 3** and is specifically designed for the **macOS Terminal** environment. It utilizes ANSI 256 colors.

## How to Run (Two Ways)

### Method 1: The Exported Version (Easy Mode)
If you just want to experience the artwork without using the command line:

1. Locate the file named `run.command` in this folder.
2. **Double-click** `run.command`.
3. A terminal window will automatically pop up, resize itself, and start the artwork.
4. Press `q` or `Q` at any time to exit the program. 
   *(Note: You can configure macOS Terminal to auto-close the window by going to Terminal > Settings > Profiles > Shell, and changing "When the shell exits" to "Close if the shell exited cleanly".)*

> **Troubleshooting:** If macOS blocks it because it was downloaded from the internet, you can `Right-Click` the file and select **Open** to bypass Gatekeeper. If it says you lack permissions, run `chmod +x run.command` in your terminal once.

### Method 2: Running from Source (For Developers)
If you prefer running it directly from the source code:

1. Open your terminal app and navigate to the project folder.
2. Make sure the window is large enough (at least **120 columns by 45 rows**), or simply maximize it.
3. Run the script using Python 3:
   ```bash
   python3 bulok.py
   ```
4. The piece will start with a 10-second title card, play through its 90-second cycle, pause for 15 seconds, and then loop continuously.
5. Press `q` or `Q` at any time to exit the program.
