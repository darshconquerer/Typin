import os
os.environ.setdefault("ESCDELAY", "25")
import curses
import scores
import ui
import words
from engine import TypingSession
WORD_COUNT = 25

def app(stdscr):
    ui.colors()
    while True:
        difficulty = ui.menu(stdscr)
        if difficulty is None:
            return
        while True:
            session = TypingSession(words.generate(difficulty, WORD_COUNT))
            if not ui.run_test(stdscr, session):
                break
            stats = session.stats()
            is_best = scores.save(difficulty, stats)
            action = ui.results(stdscr, stats, difficulty, is_best)
            if action == "quit":
                return
            if action == "menu":
                break

if __name__ == "__main__":
    curses.wrapper(app)