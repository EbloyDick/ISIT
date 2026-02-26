from PyQt6.QtWidgets import(
    QWidget, QVBoxLayout, QLineEdit,
    QPushButton, QTextEdit, QMessageBox
)
from threads.dictionary_thread import DictionaryTread
from services.file_service import save_to_history


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Электронный словарь")
        self.setGeometry(300, 300, 500, 400)

        layout = QVBoxLayout()

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Введите слово...")

        self.search_button = QPushButton("Найти")
        self.search_button.clicked.connect(self.search_word)

        self.result_area = QTextEdit()
        self.result_area.setReadOnly(True)

        layout.addWidget(self.input_field)
        layout.addWidget(self.search_button)
        layout.addWidget(self.result_area)

        self.setLayout(layout)

    def search_word(self):
        word = self.input_field.text().strip()

        if not word:
            QMessageBox.warning(self, "Ошибка", "Введите слово!")
            return
        
        self.result_area.setText("Поиск...")

        self.thread = DictionaryTread(word)
        self.thread.result_ready.connect(self.show_result)
        self.thread.error_occurred.connect(self.show_error)
        self.thread.start()

    def show_result(self, text):
        self.result_area.setText(text)
        save_to_history(self.input_field.text(), text)

    def show_error(self, message):
        self.result_area.setText(message)