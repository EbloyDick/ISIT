import requests
from config import YANDEX_API_KEY


def detect_language(word):
    if any("а" <= c.lower() <= "я" for c in word):
        return "ru"
    return "en"

def get_eng_definition(word):
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
    response = requests.get(url)
    data = response.json()

    if response.status_code != 200:
        return None
    
    result_text = ""

    for meaning in data[0]["meanings"]:
        result_text += f"\nЧасть речи: {meaning['partOfSpeech']}\n"
        for definition in meaning["definitions"]:
            result_text += f" - {definition['definition']}\n"

    return result_text

def get_rus_definition(word):
    url = (
        f"https://dictionary.yandex.net/api/v1/dicservice.json/lookup"
        f"?key={YANDEX_API_KEY}&lang=ru-en&text={word}"
    )

    response = requests.get(url, timeout=5)
    data = response.json()

    if not data.get("def"):
        return None
    
    result_text = ""

    for item in data["def"]:
        result_text += f"\nЧасть речи: {item.get('pos', '')}\n"
        for tr in item.get("tr", []):
            result_text += f" - {tr.get('text', '')}\n"

    return result_text