import json
import os
from datetime import date

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scores.json")

def load() -> dict:
    try:
        with open(PATH) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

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
