# -*- coding: utf-8 -*-
# Лабораторная работа № 1, задание 3 — вывод фильмов срезами строки.

# Исходная строка. Переопределять её нельзя, поэтому работаю только срезами.
my_favorite_movies = 'Терминатор, Пятый элемент, Аватар, Чужие, Назад в будущее'

# Первый фильм: символы с 0 по 9, запятая в срез не входит.
first_movie = my_favorite_movies[0:10]
# Последний фильм: от 42-го символа и до конца строки.
last_movie = my_favorite_movies[42:]
# Второй фильм: символы с 12 по 24.
second_movie = my_favorite_movies[12:25]
# Второй с конца фильм: символы с 35 по 39.
second_from_end = my_favorite_movies[35:40]


def main():
    # Печатаю по одному названию на строку, как требует задание.
    print(first_movie)
    print(last_movie)
    print(second_movie)
    print(second_from_end)


if __name__ == '__main__':
    main()
