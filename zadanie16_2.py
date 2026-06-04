import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QListWidget, QMessageBox

class TaskManager(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Планировщик задач")
        self.setGeometry(300, 300, 500, 400)
        self.setStyleSheet("background-color: #1e1e2f;")

        layout = QVBoxLayout()

        self.input_layout = QHBoxLayout()
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Введите новую задачу...")
        self.task_input.setStyleSheet("background-color: white; padding: 5px;")
        self.add_button = QPushButton("Добавить")
        self.add_button.setStyleSheet("background-color: #4CAF50; color: white;")
        self.add_button.clicked.connect(self.add_task)
        self.input_layout.addWidget(self.task_input)
        self.input_layout.addWidget(self.add_button)

        self.task_list = QListWidget()
        self.task_list.setStyleSheet("background-color: white;")

        self.button_layout = QHBoxLayout()
        self.delete_button = QPushButton("Удалить")
        self.delete_button.setStyleSheet("background-color: #f44336; color: white;")
        self.delete_button.clicked.connect(self.delete_task)
        self.clear_button = QPushButton("Очистить все")
        self.clear_button.setStyleSheet("background-color: #ff9800; color: white;")
        self.clear_button.clicked.connect(self.clear_tasks)
        self.button_layout.addWidget(self.delete_button)
        self.button_layout.addWidget(self.clear_button)

        layout.addLayout(self.input_layout)
        layout.addWidget(self.task_list)
        layout.addLayout(self.button_layout)

        self.setLayout(layout)

    def add_task(self):
        task = self.task_input.text().strip()
        if task:
            self.task_list.addItem(task)
            self.task_input.clear()
        else:
            QMessageBox.warning(self, "Предупреждение", "Введите задачу")

    def delete_task(self):
        current_item = self.task_list.currentItem()
        if current_item:
            self.task_list.takeItem(self.task_list.row(current_item))

    def clear_tasks(self):
        self.task_list.clear()

app = QApplication(sys.argv)
manager = TaskManager()
manager.show()
sys.exit(app.exec_())