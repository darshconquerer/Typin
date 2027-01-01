import json
import os
import sys
from datetime import date

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scores.json")

if getattr(sys, "frozen", False):
    PATH = os.path.expanduser("~/.typin-scores.json")

def load() -> dict:
    try:
        with open(PATH, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            return None
        for entries in data.values():
            if not isinstance(entries, list):
                return None
            for e in entries:
                if not isinstance(e, dict) or not isinstance(e.get("wpm"), (int, float)):
                    return None
                if not isinstance(e.get("accuracy"), (int, float)) or not isinstance(e.get("date"), str):
                    return None
        return data
    except FileNotFoundError:
        return {}
    except (OSError, ValueError):
        return None

def best(difficulty: str):
    entries = load().get(difficulty, [])
    return entries[0]["wpm"] if entries else None

def save(difficulty: str, stats: dict) -> bool:
    data = load()
    entries = data.get(difficulty, [])
    is_best = not entries or stats["wpm"] > entries[0]["wpm"]
    entries.append({"wpm": stats["wpm"], "accuracy": stats["accuracy"],
                    "date": date.today().isoformat()})
    entries.sort(key=lambda e:e["wpm"], reverse = True)
    data[difficulty] = entries[:5]
    with open(PATH, "w") as f:
        json.dump(data, f, indent=2)
    return is_best
