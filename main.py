import os
os.environ.setdefault("ESCDELAY", "25")
import curses
import scores
import ui
import words
from engine import TypingSession
INITIAL_WORDS = 40

def app(stdscr):
    ui.colors()
    while True:
        choice = ui.menu(stdscr)
        if choice is None:
            return
        difficulty, (time_label, duration) = choice
        mode_key = f"{difficulty}_{time_label}"
        while True:
            session = TypingSession(words.generate(difficulty, INITIAL_WORDS), duration=duration)
            if not ui.run_test(stdscr, session, difficulty):
                break
            stats = session.stats()
            is_best = scores.save(mode_key, stats)
            action = ui.results(stdscr, stats, mode_key, is_best)
            if action == "quit":
                return
            if action == "menu":
                break

if __name__ == "__main__":
    curses.wrapper(app)