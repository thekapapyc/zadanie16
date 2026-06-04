import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QComboBox, QPushButton, QMessageBox
from PyQt5.QtCore import Qt

API_URL = "https://api.freecurrencyapi.com/v1/latest"
API_KEY = "YOUR_FREECURRENCYAPI_API_KEY"

class CurrencyConverter(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.currencies = []
        self.fetch_currencies()

    def initUI(self):
        self.setWindowTitle("Конвертер валют")
        self.setGeometry(300, 300, 400, 200)
        self.setStyleSheet("background-color: #2c3e50;")

        layout = QVBoxLayout()

        self.from_label = QLabel("Из валюты:")
        self.from_label.setStyleSheet("color: white; font-size: 14px;")
        self.from_combo = QComboBox()
        self.from_combo.setStyleSheet("background-color: white;")

        self.to_label = QLabel("В валюту:")
        self.to_label.setStyleSheet("color: white; font-size: 14px;")
        self.to_combo = QComboBox()
        self.to_combo.setStyleSheet("background-color: white;")

        self.amount_label = QLabel("Сумма:")
        self.amount_label.setStyleSheet("color: white; font-size: 14px;")
        self.amount_input = QLineEdit()
        self.amount_input.setStyleSheet("background-color: white;")

        self.convert_button = QPushButton("Конвертировать")
        self.convert_button.setStyleSheet("background-color: #27ae60; color: white; font-size: 14px;")
        self.convert_button.clicked.connect(self.convert)

        self.result_label = QLabel("Результат: ")
        self.result_label.setStyleSheet("color: white; font-size: 16px; font-weight: bold;")

        layout.addWidget(self.from_label)
        layout.addWidget(self.from_combo)
        layout.addWidget(self.to_label)
        layout.addWidget(self.to_combo)
        layout.addWidget(self.amount_label)
        layout.addWidget(self.amount_input)
        layout.addWidget(self.convert_button)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def fetch_currencies(self):
        try:
            response = requests.get(f"{API_URL}?apikey={API_KEY}")
            data = response.json()
            if "data" in data:
                self.currencies = list(data["data"].keys())
                self.from_combo.addItems(self.currencies)
                self.to_combo.addItems(self.currencies)
            else:
                QMessageBox.critical(self, "Ошибка", "Не удалось загрузить список валют")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Ошибка подключения: {e}")

    def convert(self):
        from_currency = self.from_combo.currentText()
        to_currency = self.to_combo.currentText()
        try:
            amount = float(self.amount_input.text())
        except ValueError:
            QMessageBox.warning(self, "Предупреждение", "Введите корректную сумму")
            return

        if not from_currency or not to_currency:
            QMessageBox.warning(self, "Предупреждение", "Выберите валюты")
            return

        try:
            response = requests.get(f"{API_URL}?apikey={API_KEY}&base_currency={from_currency}&currencies={to_currency}")
            data = response.json()
            if "data" in data and to_currency in data["data"]:
                rate = data["data"][to_currency]
                result = amount * rate
                self.result_label.setText(f"Результат: {result:.2f} {to_currency}")
            else:
                QMessageBox.critical(self, "Ошибка", "Не удалось получить курс валют")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Ошибка подключения: {e}")

app = QApplication(sys.argv)
converter = CurrencyConverter()
converter.show()
sys.exit(app.exec_())