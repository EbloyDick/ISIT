import json
import os
from config import HISTORY_FILE


def ensure_history_file():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)

def save_to_history(word, result):
    ensure_history_file()

    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        history = json.load(f)

    history.append({"word": word, "result": result})

    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=4)

def load_history():
    ensure_history_file()
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)