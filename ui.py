import curses
import re
import scores
import words

DIFFICULTIES = ["easy", "medium", "hard"]
WORD_COUNT = [10, 25, 50, 100]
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
    word_mode = False
    word_idx = 1
    punctuation = False
    numbers = False
    stdscr.timeout(-1)
    while True:
        if word_mode:
            count = WORD_COUNT[word_idx]
            label, duration = f"{count} words", None
            setting = f"Words: {count}"
        else:
            count = None
            label, duration = DURATIONS[time_idx]
            setting = f"Time: {label}"

        if punctuation:
            label += " +punctuation"
        if numbers:
            label += " +numbers"

        stdscr.erase()
        center(stdscr, 2, "TERMINAL TYPING TEST", curses.A_BOLD | curses.color_pair(YELLOW))
        center(stdscr, 4, f"< {setting} >    w: Switch Mode", curses.A_BOLD | curses.color_pair(GREEN))
        center(stdscr, 6, f"p: punctuation {'ON' if punctuation else 'off'}    "
                          f"n: numbers {'ON' if numbers else 'off'}")        
        for i, d in enumerate(DIFFICULTIES):
            b = scores.best(f"{d}_{label}")
            row = f"{d.capitalize():<8} best: {b if b is not None else '__'} WPM"
            attr = curses.A_REVERSE if i == selected else 0
            center(stdscr, 8 + i * 2, f"  {row}  ", attr)
        center(stdscr, 14, "Up/Down: difficulty     Left/Right: length")
        center(stdscr, 15,  "Enter: start    q: quit", curses.A_DIM)
        key = stdscr.getch()
        if key in (curses.KEY_UP, ord("k")):
            selected = (selected - 1) % len(DIFFICULTIES)
        elif key in (curses.KEY_DOWN, ord("j")):
            selected = (selected + 1) % len(DIFFICULTIES)
        elif key in (ord("w"), ord("W")):
            word_mode = not word_mode
        elif key in(curses.KEY_LEFT, curses.KEY_RIGHT, ord("h"), ord("l"), 9):
            step = -1 if key in (curses.KEY_LEFT, ord("h")) else 1
            if word_mode:
                word_idx = (word_idx + step)% len(WORD_COUNT)
            else:
                time_idx = (time_idx + step) % len(DURATIONS)
        elif key in (ord("p"), ord("P")):
            punctuation = not punctuation
        elif key in (ord("n"), ord("N")):
            numbers = not numbers
        elif key in(curses.KEY_ENTER, 10, 13, ord("1"), ord("2"), ord("3")):
            if ord("1") <= key <= ord("3"):
                selected = key - ord("1")
            return DIFFICULTIES[selected], (label, duration, count), punctuation, numbers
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

def run_test(stdscr, session, difficulty, punctuation=False, numbers= False):
    stdscr.timeout(100)
    while not session.finished:
        if session.duration is not None and len(session.target) - len(session.typed) < 120:
           session.target += " " + words.generate(difficulty, 25, punctuation, numbers) 
        h, w = stdscr.getmaxyx()
        width = max(10, min(w - 8, 70))
        left = (w - width) // 2
        pos = layout(session.target, width)

        rem = session.remaining()
        if rem is None:
            current = 1 + session.target.count(" ", 0, len(session.typed))
            total = 1 + session.target.count(" ")
            timer_text = f"Word {current}/{total} Time {session.elapsed():.1f}s"
        else:
            timer_text = f"Left {rem:5.1f}s"

        stdscr.erase()
        center(stdscr, 1, "Type the text below.    Tab: restart     ESC = quit", curses.A_DIM)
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
        if key == 9:
            return "restart"
        if key == 27:
            return "menu"
        if key in (curses.KEY_BACKSPACE, 127, 8):
            session.backspace()
        elif 32 <= key <= 126:
            session.type_char(chr(key))
    return "finished"

def results(stdscr, stats, mode_key, is_best, previous_best):
    """Returns 'retry', 'menu' or 'quit'."""
    stdscr.timeout(-1)
    stdscr.erase()
    center(stdscr, 2, "RESULTS", curses.A_BOLD | curses.color_pair(YELLOW))
    center(stdscr, 4, f"WPM:    {stats['wpm']}   Accuracy: {stats['accuracy']}%     Time: {stats['time']}s")
    center(stdscr, 5, f"Correct chars: {stats['correct_chars']}    Mistakes: {stats['mistakes']}")
    if previous_best is None:
        center(stdscr, 7, "No score for this mode")
    else:
        difference = stats["wpm"] - previous_best
        center(stdscr, 7, f"Previous best: {previous_best} WPM      Change: {difference:+.1f} WPM")
    if is_best:
        center(stdscr, 8, "*** NEW PERSONAL BEST! ***", curses.color_pair(GREEN) | curses.A_BOLD)
    center(stdscr, 10, f"Top scores ({mode_key.replace('_', ' / ')})", curses.A_BOLD)
    for i, e in enumerate(scores.load().get(mode_key, [])):
        center(stdscr, 11 + i, f"{i+1}. {e['wpm']} {e['accuracy']}% {e['date']}")
    center(stdscr, 18, "Tab or r: retry    m: menu   q: quit", curses.A_DIM)
    while True:
        key = stdscr.getch()
        if key in (ord("r"), 9, 10, 13):
            return "retry"
        if key == ord("m"):
            return "menu"
        if key in (ord("q"), 27):
            return "quit"