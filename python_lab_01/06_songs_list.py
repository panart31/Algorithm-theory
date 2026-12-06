# -*- coding: utf-8 -*-
# Лабораторная работа № 1, задание 6 — сумма времени песен из списка и из словаря.

# Список песен: [название, длительность в минутах].
violator_songs_list = [
    ['World in My Eyes', 4.86],       # 0
    ['Sweetest Perfection', 4.43],    # 1
    ['Personal Jesus', 4.56],         # 2
    ['Halo', 4.9],                    # 3
    ['Waiting for the Night', 6.07],  # 4
    ['Enjoy the Silence', 4.20],      # 5
    ['Policy of Truth', 4.76],        # 6
    ['Blue Dress', 4.29],             # 7
    ['Clean', 5.83],                  # 8
]

# Halo — индекс 3, Enjoy the Silence — 5, Clean — 8. Второе поле пары — время.
# round(..., 3) убирает погрешность сложения чисел с плавающей точкой.
three_songs = round(
    violator_songs_list[3][1] + violator_songs_list[5][1] + violator_songs_list[8][1],
    3,
)

# Те же песни, но уже словарём: название -> длительность.
violator_songs_dict = {
    'World in My Eyes': 4.76,
    'Sweetest Perfection': 4.43,
    'Personal Jesus': 4.56,
    'Halo': 4.30,
    'Waiting for the Night': 6.07,
    'Enjoy the Silence': 4.6,
    'Policy of Truth': 4.88,
    'Blue Dress': 4.18,
    'Clean': 5.68,
}

# Три другие песни достаю по ключу и тоже округляю до трёх знаков.
other_three = round(
    violator_songs_dict['Sweetest Perfection']
    + violator_songs_dict['Policy of Truth']
    + violator_songs_dict['Blue Dress'],
    3,
)


def main():
    # Печатаю обе суммы в формате из задания.
    print('Три песни звучат', three_songs, 'минут')
    print('А другие три песни звучат', other_three, 'минут')


if __name__ == '__main__':
    main()
