# -*- coding: utf-8 -*-
"""Окно для лабораторной работы № 1.

Интерфейс отделён от заданий: окно только выбирает файл задания,
запускает его и показывает результат. Сами задания ничего не знают
про интерфейс, поэтому каждое можно по-прежнему запустить из консоли.
"""

import contextlib
import importlib.util
import io
import sys
from pathlib import Path

from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QListWidget,
                               QMainWindow, QPlainTextEdit, QPushButton,
                               QVBoxLayout, QWidget)

BASE_DIR = Path(__file__).resolve().parent

TASKS = [
    ("00_distance.py", "Расстояния между городами"),
    ("01_circle.py", "Круг, трапеция и точки"),
    ("02_operations.py", "Расстановка знаков"),
    ("03_favorite_movies.py", "Фильмы срезами"),
    ("04_my_family.py", "Рост семьи"),
    ("05_zoo.py", "Зоопарк"),
    ("06_songs_list.py", "Время песен"),
    ("07_secret.py", "Расшифровка фразы"),
    ("08_garden.py", "Множества цветов"),
    ("09_shopping.py", "Магазины и цены"),
    ("10_store.py", "Склад"),
]


class TaskRunner:
    """Запускает файл задания и возвращает то, что он напечатал."""

    def __init__(self, folder=BASE_DIR):
        self.folder = Path(folder)

    def run(self, filename):
        """Загружаю модуль по пути и перехватываю его вывод."""
        path = self.folder / filename
        module = self._load(path)
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            module.main()
        return buffer.getvalue()

    @staticmethod
    def _load(path):
        """Имя файла начинается с цифры, поэтому импортирую по пути."""
        spec = importlib.util.spec_from_file_location(f"task_{path.stem}", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module


class LabWindow(QMainWindow):
    """Главное окно: слева список заданий, справа результат."""

    def __init__(self, runner=None):
        super().__init__()
        self.runner = runner or TaskRunner()
        self.setWindowTitle("Лабораторная работа № 1")
        self.resize(900, 600)
        self._build_ui()

    def _build_ui(self):
        """Собираю список заданий и область вывода."""
        self.list = QListWidget()
        for filename, title in TASKS:
            self.list.addItem(title)
        self.list.currentRowChanged.connect(self._on_select)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)

        self.run_button = QPushButton("Выполнить")
        self.run_button.clicked.connect(self.run_current)
        self.all_button = QPushButton("Выполнить все")
        self.all_button.clicked.connect(self.run_all)

        buttons = QHBoxLayout()
        buttons.addWidget(self.run_button)
        buttons.addWidget(self.all_button)

        right = QVBoxLayout()
        right.addWidget(self.output, 1)
        right.addLayout(buttons)

        left = QVBoxLayout()
        left.addWidget(QLabel("Задания"))
        left.addWidget(self.list, 1)

        layout = QHBoxLayout()
        layout.addLayout(left, 1)
        layout.addLayout(right, 2)

        central = QWidget()
        central.setLayout(layout)
        self.setCentralWidget(central)
        self.list.setCurrentRow(0)

    def _on_select(self, row):
        """Показываю название выбранного задания в заголовке."""
        if 0 <= row < len(TASKS):
            self.setWindowTitle(f"Лабораторная работа № 1 — {TASKS[row][1]}")

    def run_current(self):
        """Запускаю выбранное задание."""
        row = self.list.currentRow()
        if 0 <= row < len(TASKS):
            filename, title = TASKS[row]
            text = f"=== {title} ===" + "\n\n" + self.runner.run(filename)
            self.output.setPlainText(text)

    def run_all(self):
        """Запускаю все задания по порядку."""
        parts = []
        for filename, title in TASKS:
            parts.append(f"=== {title} ===")
            parts.append(self.runner.run(filename).rstrip())
        self.output.setPlainText(("\n\n").join(parts))


def run():
    """Запускаю окно лабораторной."""
    app = QApplication.instance() or QApplication(sys.argv)
    window = LabWindow()
    window.show()
    return app.exec()
