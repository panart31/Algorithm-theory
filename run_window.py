# -*- coding: utf-8 -*-
"""Запуск окна первой лабораторной работы."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "python_lab_01"))

from window import run


if __name__ == "__main__":
    sys.exit(run())
