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
        difficulty, (label, duration, count), punctuation, numbers = choice
        mode_key = f"{difficulty}_{label}"
        while True:
            target = words.generate(difficulty, count or INITIAL_WORDS, punctuation, numbers)
            session = TypingSession(target, duration=duration)
            action = ui.run_test(stdscr, session, difficulty, punctuation, numbers)

            if action == "restart":
                continue
            if action == "menu":
                break
            stats = session.stats()
            previous_best = scores.best(mode_key)
            is_best = scores.save(mode_key, stats)
            action = ui.results(stdscr, stats, mode_key, is_best, previous_best)
            if action == "quit":
                return
            if action == "menu":
                break

if __name__ == "__main__":
    curses.wrapper(app)