# -*- coding: utf-8 -*-
# Лабораторная работа № 1 — запуск всех заданий по очереди одним файлом.

import os
import runpy

# Папка, в которой лежит этот файл: так пути работают из любого места.
folder = os.path.dirname(os.path.abspath(__file__))

# Список заданий в том порядке, в котором их нужно запускать.
files = [
    '00_distance.py',
    '01_circle.py',
    '02_operations.py',
    '03_favorite_movies.py',
    '04_my_family.py',
    '05_zoo.py',
    '06_songs_list.py',
    '07_secret.py',
    '08_garden.py',
    '09_shopping.py',
    '10_store.py',
]


def main():
    # Прохожу по списку файлов.
    for name in files:
        # Печатаю заголовок, чтобы было видно, где чей вывод.
        print('-----', name, '-----')
        # runpy выполняет файл как отдельную программу, со своим main.
        runpy.run_path(os.path.join(folder, name), run_name='__main__')
        # Пустая строка отделяет вывод одного задания от другого.
        print()


if __name__ == '__main__':
    main()
