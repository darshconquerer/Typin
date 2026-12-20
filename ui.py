import curses
import re
import scores

DIFFICULTIES = ["easy", "medium", "hard"]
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
    stdscr.timeout(-1)
    while True:
        stdscr.erase()
        center(stdscr, 2, "TERMINAL TYPING TEST", curses.A_BOLD | curses.color_pair(YELLOW))
        center(stdscr, 4, "Choose difficulty (Up/Down + Enter, or 1-3)")
        for i, d in enumerate(DIFFICULTIES):
            b = scores.best(d)
            label = f"{d.capitalize():<8} best: {b if b else '__'} WPM"
            attr = curses.A_REVERSE if i == selected else 0
            center(stdscr, 6 + i * 2, f"  {label}  ", attr)
        center(stdscr, 13, "q: quit", curses.A_DIM)
        key = stdscr.getch()
        if key in (curses.KEY_UP, ord("k")):
            selected = (selected - 1) % 3
        elif key in (curses.KEY_DOWN, ord("j")):
            selected = (selected + 1) % 3
        elif key in(ord("1"), ord("2"), ord("3")):
            return DIFFICULTIES[key - ord("1")]
        elif key in(curses.KEY_ENTER, 10, 13):
            return DIFFICULTIES[selected]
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

def run_test(stdscr, session):
    stdscr.timeout(100)
    while not session.finished:
        h, w = stdscr.getmaxyx()
        width = max(10, min(w - 8, 70))
        left = (w - width) // 2
        pos = layout(session.target, width)

        stdscr.erase()
        center(stdscr, 1, "Type the text below. ESC = quit", curses.A_DIM)
        center(stdscr, 3, f"Time {session.elapsed():5.1f}s  WPM {session.wpm():5.1f}"
               f"   Accuracy {session.accuracy():5.1f}%", curses.color_pair(YELLOW))

        n = len(session.typed)
        for i, ch in enumerate(session.target):
            r, c = pos[i]
            if i < n:
                attr = curses.color_pair(GREEN if session.typed[i] == ch else RED)
            else: 
                attr = curses.color_pair(WHITE) | curses.A_DIM
            if i == n:
                attr |= curses.A_UNDERLINE | curses.A_DIM
            try:
                stdscr.addstr(6 + r, left + c, ch, attr)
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

