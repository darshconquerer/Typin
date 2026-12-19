import time

class TypingSession:
    def __init__(self, target: str):
        self.target = target
        self.typed: list[str] = []
        self.start: float | None = None
        self.end: float | None = None
        self.keystrokes = 0
        self.errors = 0

        @property
        def finished(self) -> bool:
            return self.end is not None

        def type_char(self, ch: str) -> None:
            if self.finished or len(self.typed) >= len(self.target):
                return
            if self.start is None:
                self.start = time.time()
            self.keystrokes += 1
            if ch != self.target[len(self.typed)]:
                self.errors += 1
            self.typed.append(ch)
            if len(self.typed) == len(self.target):
                self.end = time.time()

        def backspace(self)-> None:
            if self.typed and not self.finished:
                self.typed.pop()
        def elapsed(self) ->float:
            if self.start is None:
                return 0.0
            return (self.end or time.time()) - self.start
        def correct_chars(self) -> int:
            return sum(1 for i, c in enumerate(self.typed) if c == self.target[i])
        def wpm(self) -> float:
            minutes = self.elapsed() / 60
            return (self.correct_chars() / 5) / minutes if minutes > 0 else 0.0
        def accuracy(self) -> float:
            if self.keystrokes == 0:
                return 100.0
            return (self.keystrokes - self.errors) / self.keystrokes * 100
        def stats(self) -> dict:
            return {"wpm": round(self.wpm(), 1),
                    "accuracy": round(self.accuracy(), 1),
                    "time": round(self.elapsed(), 1)}
        