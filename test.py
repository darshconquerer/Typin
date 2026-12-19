import time
from engine import TypingSession

def test_perfect():
    s = TypingSession("hello world")
    for c in "hello world":
        s.type_char(c)
    assert s.finished and s.accuracy() == 100.0

def test_errors_and_backspace():
    s = TypingSession("abc")
    s.type_char("x"); s.backspace(); s.type_char("a"); s.type_char("b"); s.type_char("c")
    assert s.finished and s.errors == 1 and s.accuracy() == 75.0

def test_wpm():
    s = TypingSession("a" * 50)
    s.type_char("a"); s.start -= 60
    for _ in range(49): s.type_char("a")
    assert 9.5 < s.wpm() < 10.5

if __name__ == "__main__":
    test_perfect(); test_errors_and_backspace(); test_wpm; print("all tests passed")