# -*- coding: utf-8 -*-
# Лабораторная работа № 1, задание 8 — множества цветов в саду и на лугу.

# Цветы, сорванные в саду. В кортеже есть повторы.
garden = ('ромашка', 'роза', 'одуванчик', 'ромашка', 'гладиолус', 'подсолнух', 'роза', )

# Цветы, сорванные на лугу. Повторы тоже есть.
meadow = ('клевер', 'одуванчик', 'ромашка', 'клевер', 'мак', 'одуванчик', 'ромашка', )

# Третья категория — гордые цветы.
proud = ('роза', 'лилия', 'гладиолус', 'мак', 'одуванчик', 'тюльпан', )

# set убирает повторы и превращает кортеж в множество.
garden_set = set(garden)
meadow_set = set(meadow)
proud_set = set(proud)

# Объединение | даёт все виды цветов, которые есть хотя бы где-то.
all_flowers = garden_set | meadow_set

# Пересечение & оставляет то, что растёт и в саду, и на лугу.
both = garden_set & meadow_set

# Разность - оставляет только садовые цветы, которых нет на лугу.
only_garden = garden_set - meadow_set

# Обратная разность — только луговые цветы, которых нет в саду.
only_meadow = meadow_set - garden_set

# Дальше те же действия, но уже с третьей категорией.
# Объединение трёх множеств — все цветы, которые вообще встречались.
all_three = garden_set | meadow_set | proud_set

# Только в новой категории: нет ни в саду, ни на лугу.
only_proud = proud_set - garden_set - meadow_set

# Есть и в новой категории, и на лугу.
proud_and_meadow = proud_set & meadow_set

# Есть в саду и в новой категории, но не на лугу.
proud_and_garden = (proud_set & garden_set) - meadow_set

# Есть сразу во всех трёх категориях.
common_all = garden_set & meadow_set & proud_set


def main():
    # Печатаю четыре результата по порядку из задания.
    print(all_flowers)
    print(both)
    print(only_garden)
    print(only_meadow)
    print(all_three)
    print('только в третьей категории:', only_proud)
    print('в третьей и на лугу:', proud_and_meadow)
    print('в саду и третьей, но не на лугу:', proud_and_garden)
    print('во всех трёх:', common_all)


if __name__ == '__main__':
    main()
