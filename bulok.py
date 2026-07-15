import curses
import time
import random
import math
import sys

# Fixed terminal dimensions
TARGET_WIDTH = 120
TARGET_HEIGHT = 40

# Apple dimensions and positioning
APPLE_WIDTH = 70
APPLE_HEIGHT = 28
APPLE_X = (TARGET_WIDTH - APPLE_WIDTH) // 2
APPLE_Y = (TARGET_HEIGHT - APPLE_HEIGHT) // 2 - 2

# Characters for organic apple texture (sorted dense to light for 3D shading)
ORGANIC_CHARS = ['@', '%', '#', '&', '*', '+', '=', '-', ':', '.']
# Financial / corporate characters for decay
DECAY_CHARS = ['$', '₱', '%', '^', '0', '1', '/', '\\', '|', 'X']

# Ticker data for different acts
TICKERS = {
    2: [
        "SUBJECT: MALUS DOMESTICA (APPLE)",
        "GRADE: EXPORT STANDARD | REJECTS: LOCAL MARKET",
        "GLOBAL POST-HARVEST LOSS: 14% (FAO) | YIELD/HA 40.2T",
        "AESTHETIC GRADE A | BRUISE TOLERANCE < 2%"
    ],
    3: [
        "OPTIMIZE | SHELF-LIFE +14D | UNIT COST -8% | FLAVOR: N/A",
        "CULTIVAR LOCKED: 3 VARIETIES = 90% OF SHELF SPACE",
        "LOGISTICS HUB DELAY - EXPECT 4% SPOILAGE INCREASE | MITIGATION: CHEMICAL RIPENING"
    ],
    4: [
        "SPOILAGE: 1.3B TONS/YR | ROI: +12% | ACCEPTABLE LOSS",
        "PRICE VOLATILITY HEDGED | TASTE VARIABLE: DEPRECATED",
        "SYSTEMIC EFFICIENCY AT 99.9% | NUTRITIONAL VALUE NON-FACTOR"
    ]
}

APPLE_TEMPLATE = [
    "                                                                        ",
    "                                                                        ",
    "                                       |                                ",
    "                                      ||      ,                         ",
    "                                     ||     ,,,                         ",
    "                                    ||    ,,,,,                         ",
    "                                   ||  ,,,,,,,,                         ",
    "                                  || ,,,,,,,,,,                         ",
    "                                 ||,,,,,,,,,,,,                         ",
    "                       @@@@@     ||,,,,,,,,,,    @@@@@                  ",
    "                    @@@@@@@@@@@  ||,,,,,,,,   @@@@@@@@@@@               ",
    "                  @@@@@@@@@@@@@@@||,,,,,,   @@@@@@@@@@@@@@@             ",
    "                 @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@            ",
    "                @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@           ",
    "               @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@          ",
    "              @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@         ",
    "              @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@         ",
    "             @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@        ",
    "             @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@        ",
    "             @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@        ",
    "             @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@        ",
    "              @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@         ",
    "               @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@          ",
    "                @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@           ",
    "                 @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@            ",
    "                  @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@             ",
    "                   @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@              ",
    "                     @@@@@@@@@@@@@     @@@@@@@@@@@@@@@@@                ",
    "                        @@@@@@@@          @@@@@@@@@@@                   ",
    "                                                                        "
]

def generate_apple_shape():
    """Generates a 2D array representing the apple's shape and initial characters."""
    apple = []
    
    start_y = (APPLE_HEIGHT - len(APPLE_TEMPLATE)) // 2
    start_x = (APPLE_WIDTH - len(APPLE_TEMPLATE[0])) // 2
    
    for y in range(APPLE_HEIGHT):
        row = []
        for x in range(APPLE_WIDTH):
            if start_y <= y < start_y + len(APPLE_TEMPLATE) and start_x <= x < start_x + len(APPLE_TEMPLATE[0]):
                template_char = APPLE_TEMPLATE[y - start_y][x - start_x]
                
                if template_char == ' ':
                    row.append(None)
                else:
                    if template_char == '@':
                        char = random.choice(ORGANIC_CHARS)
                        part = 'body'
                    elif template_char == ',':
                        char = random.choice([',', ';', '"', '^', '`', '\'', '~', '-', '_', '.'])
                        part = 'leaf'
                    elif template_char == '|':
                        char = random.choice(['|', 'I', 'l', 'i', '!', ':', '.'])
                        part = 'stem'
                        
                    row.append({'char': char, 'type': 'organic', 'part': part, 'warmth': 1.0, 'blush': 0, 'active': True})
            else:
                row.append(None)
        apple.append(row)
    return apple

def setup_colors():
    curses.start_color()
    curses.use_default_colors()
    
    if curses.COLORS >= 256:
        # Initialize custom 256 colors for the apple
        curses.init_pair(1, 196, -1) # Bright red
        curses.init_pair(2, 160, -1) # Darker red
        curses.init_pair(3, 118, -1) # Bright yellow-green (blush)
        curses.init_pair(4, 220, -1) # Gold (highlights)
        curses.init_pair(9, 46, -1)  # Bright green (leaf)
        curses.init_pair(10, 94, -1) # Brown (stem)
        
        # Decay colors
        curses.init_pair(5, 240, -1) # Dark gray
        curses.init_pair(6, 67, -1)  # Corporate blue/steel
        curses.init_pair(7, 250, -1) # Light gray
        curses.init_pair(8, 232, 250) # Inverted
    else:
        # Fallback to basic 8 colors
        curses.init_pair(1, curses.COLOR_RED, -1)
        curses.init_pair(2, curses.COLOR_RED, -1)
        curses.init_pair(3, curses.COLOR_GREEN, -1)
        curses.init_pair(4, curses.COLOR_YELLOW, -1)
        
        curses.init_pair(5, curses.COLOR_CYAN, -1)
        curses.init_pair(6, curses.COLOR_BLUE, -1)
        curses.init_pair(7, curses.COLOR_WHITE, -1)
        curses.init_pair(8, curses.COLOR_BLACK, curses.COLOR_WHITE)
        curses.init_pair(9, curses.COLOR_GREEN, -1)
        curses.init_pair(10, curses.COLOR_YELLOW, -1)

def get_color_for_apple(cell, phase):
    """Determine the color pair based on the cell's state and current phase (0 to 1)."""
    if cell['type'] == 'decay':
        if phase > 0.8:
            return curses.color_pair(7) # Light gray / White
        else:
            return curses.color_pair(random.choice([5, 6, 7])) # Steel, Gray, White
            
    # Organic colors fade to cold as phase increases
    if phase > 0.5 and random.random() < (phase - 0.5) * 2:
        return curses.color_pair(random.choice([5, 6])) # Turn into gray/steel
        
    if phase < 0.25:
        # Fresh apple
        if cell.get('part') == 'leaf':
            return curses.color_pair(9) # Bright Green Leaf
        elif cell.get('part') == 'stem':
            return curses.color_pair(10) # Brown Stem
        else:
            return curses.color_pair(1) # Solid bright red body
    elif phase < 0.5:
        # Dull colors
        if cell.get('part') == 'leaf':
            return curses.color_pair(3) # Leaf turns yellow-green
        elif cell.get('part') == 'stem':
            return curses.color_pair(10) # Brown stem stays
        else:
            return curses.color_pair(2) # Dark red body
    else:
        return curses.color_pair(1)

def draw_title_card(stdscr):
    stdscr.clear()
    
    title = [
        "██████╗ ██╗   ██╗██║      ██████╗ ██╗  ██╗",
        "██╔══██╗██║   ██║██║     ██╔═══██╗██║ ██╔╝",
        "██████╔╝██║   ██║██║     ██║   ██║█████╔╝ ",
        "██╔══██╗██║   ██║██║     ██║   ██║██╔═██╗ ",
        "██████╔╝╚██████╔╝███████╗╚██████╔╝██║  ██╗",
        "╚═════╝  ╚═════╝ ╚══════╝ ╚═════╝ ╚═╝  ╚═╝",
        "                                          "
    ]
    
    start_y = TARGET_HEIGHT // 2 - len(title) - 2
    for i, line in enumerate(title):
        try:
            stdscr.addstr(start_y + i, (TARGET_WIDTH - len(line)) // 2, line, curses.color_pair(1) | curses.A_BOLD)
        except curses.error:
            pass
    
    name = "by Keene Brigado"
    try:
        stdscr.addstr(start_y + len(title) + 1, (TARGET_WIDTH - len(name)) // 2, name, curses.color_pair(7))
    except curses.error:
        pass
    
    desc_lines = [
        "An apple is a classic symbol of temptation. This project mirrors the greed",
        "driving modern capitalism: profit-seeking that inflates prices until basic",
        "necessities become hard to afford.",
        "",
        "As the script runs, it rots the apple, replacing its organic structure with",
        "financial symbols and blank space. That decay ties capitalist temptation to",
        "commodification, showing how financial extraction consumes and corrupts",
        "the food systems we depend on."
    ]
    
    for i, line in enumerate(desc_lines):
        try:
            stdscr.addstr(start_y + len(title) + 4 + i, (TARGET_WIDTH - len(line)) // 2, line, curses.color_pair(7))
        except curses.error:
            pass
    
    stdscr.refresh()
    
    # Wait 10 seconds, allow early skip with any key
    start_time = time.time()
    while time.time() - start_time < 10:
        if stdscr.getch() != -1:
            break
        time.sleep(0.1)

def run_animation(stdscr):
    curses.curs_set(0) # Hide cursor
    stdscr.nodelay(1)  # Non-blocking input
    setup_colors()
    
    h, w = stdscr.getmaxyx()
    if h < TARGET_HEIGHT or w < TARGET_WIDTH:
        stdscr.clear()
        stdscr.addstr(0, 0, f"Terminal too small! Need {TARGET_WIDTH}x{TARGET_HEIGHT}, got {w}x{h}.")
        stdscr.addstr(1, 0, "Please resize your terminal and restart.")
        stdscr.refresh()
        time.sleep(5)
        return
        
    while True:
        draw_title_card(stdscr)
        
        stdscr.clear()
        apple = generate_apple_shape()
        
        # Timing setup
        start_time = time.time()
        
        # Act durations
        act1_dur = 15
        act2_dur = 20
        act3_dur = 20
        act4_dur = 20
        act5_dur = 15
        total_decay_dur = act1_dur + act2_dur + act3_dur + act4_dur
        
        # Ticker state
        ticker_offset = 0
        ticker_text = ""
        last_ticker_update = time.time()
        current_ticker_act = 0
        
        while True:
            elapsed = time.time() - start_time
            
            if elapsed > total_decay_dur + act5_dur:
                break # End of animation sequence, pause and loop
            
            # Determine Act
            if elapsed < act1_dur:
                act = 1
                phase = 0.0
            elif elapsed < act1_dur + act2_dur:
                act = 2
                phase = (elapsed - act1_dur) / act2_dur * 0.33
            elif elapsed < act1_dur + act2_dur + act3_dur:
                act = 3
                phase = 0.33 + (elapsed - act1_dur - act2_dur) / act3_dur * 0.33
            elif elapsed < total_decay_dur:
                act = 4
                phase = 0.66 + (elapsed - act1_dur - act2_dur - act3_dur) / act4_dur * 0.34
            else:
                act = 5
                phase = 1.0
                
            stdscr.erase()
            
            # --- Rendering Act 1-4 (Apple) ---
            if act < 5:
                # Update apple state based on phase
                if phase > 0:
                    decay_prob = (phase ** 2) * 0.05 # Accelerating decay
                    for y in range(APPLE_HEIGHT):
                        for x in range(APPLE_WIDTH):
                            cell = apple[y][x]
                            if cell and cell['active'] and cell['type'] == 'organic':
                                # Edges decay first (lower warmth generally means closer to edge in our generation)
                                edge_factor = 1.0 - cell['warmth']
                                if random.random() < decay_prob + (edge_factor * decay_prob * 2):
                                    cell['type'] = 'decay'
                                    cell['char'] = random.choice(DECAY_CHARS)
                                    
                if act == 4:
                    # In act 4, cells start disappearing
                    disappear_prob = ((phase - 0.66) / 0.34) * 0.02
                    for y in range(APPLE_HEIGHT):
                        for x in range(APPLE_WIDTH):
                            cell = apple[y][x]
                            if cell and cell['active'] and random.random() < disappear_prob:
                                cell['active'] = False
                                
                # Draw Apple
                for y in range(APPLE_HEIGHT):
                    for x in range(APPLE_WIDTH):
                        cell = apple[y][x]
                        if cell and cell['active']:
                            try:
                                color = get_color_for_apple(cell, phase)
                                stdscr.addch(APPLE_Y + y, APPLE_X + x, cell['char'], color)
                            except curses.error:
                                pass # Ignore writing out of bounds if terminal resized weirdly
                                
                # Draw Text
                if act == 1:
                    label1 = "Malus domestica, Apple cultivar"
                    label2 = "\"An apple a day keeps the doctor away, but at what cost to the soil?\""
                    try:
                        stdscr.addstr(TARGET_HEIGHT - 6, (TARGET_WIDTH - len(label1)) // 2, label1, curses.color_pair(1) | curses.A_ITALIC)
                        stdscr.addstr(TARGET_HEIGHT - 4, (TARGET_WIDTH - len(label2)) // 2, label2, curses.color_pair(2))
                    except:
                        pass
                
                # Update and Draw Ticker for Act 2-4
                if act >= 2:
                    if current_ticker_act != act or not ticker_text:
                        current_ticker_act = act
                        ticker_text = "   ***   ".join(TICKERS[act]) + "   ***   "
                        
                    if time.time() - last_ticker_update > 0.15: # Ticker speed
                        ticker_offset += 1
                        last_ticker_update = time.time()
                        
                    display_text = (ticker_text * 10)[ticker_offset % len(ticker_text) : (ticker_offset % len(ticker_text)) + TARGET_WIDTH]
                    try:
                        stdscr.addstr(TARGET_HEIGHT - 1, 0, display_text.ljust(TARGET_WIDTH), curses.color_pair(7) | curses.A_REVERSE)
                    except curses.error:
                        pass
                        
            # --- Rendering Act 5 (Data Grid) ---
            else:
                act5_elapsed = elapsed - total_decay_dur
                grid_chars_revealed = int((act5_elapsed / (act5_dur - 5)) * (TARGET_WIDTH * TARGET_HEIGHT)) # Reveal over 10s, hold for 5s
                
                # Draw spreadsheet grid
                count = 0
                for y in range(0, TARGET_HEIGHT - 2, 2):
                    for x in range(0, TARGET_WIDTH, 15):
                        if count > grid_chars_revealed:
                            break
                        val = f"{random.uniform(0, 100):.2f}"
                        if random.random() < 0.2:
                            val = random.choice(DECAY_CHARS) * 4
                        try:
                            stdscr.addstr(y, x, val.rjust(10), curses.color_pair(5))
                        except:
                            pass
                        count += 1
                        
                # Draw final text if fully revealed
                if act5_elapsed > act5_dur - 5:
                    final_text = "\"The spreadsheet cannot taste sweetness.\""
                    try:
                        stdscr.addstr(TARGET_HEIGHT // 2, (TARGET_WIDTH - len(final_text)) // 2, final_text, curses.color_pair(7) | curses.A_BOLD)
                    except:
                        pass
                        
            stdscr.refresh()
            
            # Check for exit
            c = stdscr.getch()
            if c == ord('q') or c == ord('Q'):
                return
                
            time.sleep(0.05) # Frame rate cap
            
        # 15 second pause at the end before looping
        stdscr.clear()
        title = "B U L O K"
        try:
            stdscr.addstr(TARGET_HEIGHT // 2, (TARGET_WIDTH - len(title)) // 2, title, curses.color_pair(7) | curses.A_BOLD)
        except:
            pass
        stdscr.refresh()
        
        # Wait 15 seconds, allowing early exit with 'q'
        pause_start = time.time()
        while time.time() - pause_start < 15:
            c = stdscr.getch()
            if c == ord('q') or c == ord('Q'):
                return
            time.sleep(0.1)

def main():
    # Attempt to resize the terminal before starting curses
    try:
        sys.stdout.write('\x1b[8;45;120t')
        sys.stdout.flush()
        time.sleep(0.2) # Give the terminal a moment to physically resize
    except:
        pass
        
    curses.wrapper(run_animation)

if __name__ == "__main__":
    main()
