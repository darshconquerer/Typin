import curses
import re
import scores
import words

DIFFICULTIES = ["easy", "medium", "hard"]
DURATIONS = [
    ("15s", 15),
    ("30s", 30),
    ("1 min", 60),
    ("5 min", 300),
    ("10 min", 600),
    ("15 min", 900),
]
GREEN, RED, WHITE, YELLOW = 1, 2, 3, 4

def colors():
    curses.curs_set(0)
    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(GREEN, curses.COLOR_GREEN, -1)
    curses.init_pair(RED, curses.COLOR_RED, -1)
    curses.init_pair(WHITE, curses.COLOR_WHITE, -1)
    curses.init_pair(YELLOW, curses.COLOR_YELLOW, -1)

def center(stdscr, y, text, attr=0):
    h, w = stdscr.getmaxyx()
    if 0 <= y < h:
        stdscr.addstr(y, max(0, (w - len(text)) // 2), text[: w - 1], attr)

def menu(stdscr):
    selected = 0
    time_idx = 1
    stdscr.timeout(-1)
    while True:
        time_label, _ = DURATIONS[time_idx]
        stdscr.erase()
        center(stdscr, 2, "TERMINAL TYPING TEST", curses.A_BOLD | curses.color_pair(YELLOW))
        center(stdscr, 4, "Up/Down: difficulty  Left/Right: time    Enter:start")
        center(stdscr, 6, f"< Time: {time_label} >", curses.A_BOLD | curses.color_pair(GREEN))
        for i, d in enumerate(DIFFICULTIES):
            b = scores.best(f"{d}_{time_label}")
            label = f"{d.capitalize():<8} best: {b if b else '__'} WPM"
            attr = curses.A_REVERSE if i == selected else 0
            center(stdscr, 8 + i * 2, f"  {label}  ", attr)
        center(stdscr, 15, "q: quit", curses.A_DIM)
        key = stdscr.getch()
        if key in (curses.KEY_UP, ord("k")):
            selected = (selected - 1) % len(DIFFICULTIES)
        elif key in (curses.KEY_DOWN, ord("j")):
            selected = (selected + 1) % len(DIFFICULTIES)
        elif key in (curses.KEY_LEFT, ord("h")):
            time_idx = (time_idx - 1) % len(DURATIONS)  
        elif key in (curses.KEY_RIGHT, ord("l"), 9):
            time_idx = (time_idx + 1) % len(DURATIONS)
        elif key in(ord("1"), ord("2"), ord("3")):
            return DIFFICULTIES[key - ord("1")], DURATIONS[time_idx]
        elif key in(curses.KEY_ENTER, 10, 13):
            return DIFFICULTIES[selected], DURATIONS[time_idx]
        elif key in (ord("q"), 27):
            return None

def layout(target, width):
    positions, row, col = [], 0, 0
    for token in re.findall(r"\S+\s?", target):
        if col + len(token.rstrip()) > width:
            row, col = row + 1, 0
        for _ in token:
            positions.append((row, col))
            col += 1
    return positions

def run_test(stdscr, session, difficulty):
    stdscr.timeout(100)
    while not session.finished:
        if session.duration is not None and len(session.target) - len(session.typed) < 120:
           session.target += " " + words.generate(difficulty, 25) 
        h, w = stdscr.getmaxyx()
        width = max(10, min(w - 8, 70))
        left = (w - width) // 2
        pos = layout(session.target, width)

        rem = session.remaining()
        timer_text = f"Left {rem:5.1f}s" if rem is not None else f"Time {session.elapsed():5.1f}s"

        stdscr.erase()
        center(stdscr, 1, "Type the text below. ESC = quit", curses.A_DIM)
        center(stdscr, 3, f"{timer_text}  WPM {session.wpm():5.1f} Accuracy {session.accuracy():5.1f}%", 
               curses.color_pair(YELLOW),
            )

        n = len(session.typed)
        cur_row = pos [min(n, len(pos) - 1)][0] if pos else 0
        max_rows = max(1, h - 8)
        top_row = max(0, cur_row - 2)

        for i, ch in enumerate(session.target):
            r, c = pos[i]
            if r < top_row or r >= top_row + max_rows:
                continue
            if i < n:
                attr = curses.color_pair(GREEN if session.typed[i] == ch else RED)
            else: 
                attr = curses.color_pair(WHITE) | curses.A_DIM
            if i == n:
                attr |= curses.A_UNDERLINE | curses.A_DIM
            try:
                stdscr.addstr(6 + (r - top_row), left + c, ch, attr)
            except curses.error:
                pass
        stdscr.refresh()

        key = stdscr.getch()
        if key == -1:
            continue
        if key == 27:
            return False
        if key in (curses.KEY_BACKSPACE, 127, 8):
            session.backspace()
        elif 32 <= key <= 126:
            session.type_char(chr(key))
    return True

def results(stdscr, stats, difficulty, is_best):
    """Returns 'retry', 'menu' or 'quit'."""
    stdscr.timeout(-1)
    stdscr.erase()
    center(stdscr, 2, "RESULTS", curses.A_BOLD | curses.color_pair(YELLOW))
    center(stdscr, 4, f"WPM:    {stats['wpm']}")
    center(stdscr, 5, f"Accuracy:   {stats['accuracy']}%")
    center(stdscr, 6, f"Time:   {stats['time']}s")
    if is_best:
        center(stdscr, 8, "*** NEW PERSONAL BEST! ***", curses.color_pair(GREEN) | curses.A_BOLD)
    center(stdscr, 10, f"Top scores ({difficulty})", curses.A_BOLD)
    for i, e in enumerate(scores.load().get(difficulty, [])):
        center(stdscr, 11 + i, f"{i+1}. {e['wpm']} {e['accuracy']}% {e['date']}")
    center(stdscr, 18, "r: retry    m: menu   q: quit", curses.A_DIM)
    while True:
        key = stdscr.getch()
        if key in (ord("r"), 10, 13):
            return "retry"
        if key == ord("m"):
            return "menu"
        if key in (ord("q"), 27):
            return "quit"

