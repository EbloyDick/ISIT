from PyQt6.QtCore import QThread, pyqtSignal
from services.api_service import (
    detect_language,
    get_eng_definition,
    get_rus_definition
)


class DictionaryTread(QThread):
    result_ready = pyqtSignal(str)
    error_occurred = pyqtSignal(str)

    def __init__(self, word):
        super().__init__()
        self.word = word

    def run(self):
        try:
            lang = detect_language(self.word)

            if lang == "en":
                result = get_eng_definition(self.word)
            else:
                result = get_rus_definition(self.word)

            if result:
                self.result_ready.emit(result)
            else:
                self.error_occurred.emit("Слово не найдено.")

        except Exception as e:
            self.error_occurred.emit(f"Ошибка: {str(e)}")