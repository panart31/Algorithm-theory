# -*- coding: utf-8 -*-
# Лабораторная работа № 1, задание 5 — операции со списком на примере зоопарка.

# Исходный список животных в зоопарке.
zoo = ['lion', 'kangaroo', 'elephant', 'monkey']

# insert(1, 'bear') ставит медведя на позицию 1 — между львом и кенгуру.
zoo.insert(1, 'bear')
# Делаю копию списка, чтобы показать его состояние именно на этом шаге.
zoo_after_bear = zoo[:]

# Птицы, которых нужно поселить в последние клетки.
birds = ['rooster', 'ostrich', 'lark']
# extend добавляет элементы другого списка по одному в конец.
zoo.extend(birds)
# Снова сохраняю копию состояния.
zoo_after_birds = zoo[:]

# remove удаляет первый элемент с указанным значением.
zoo.remove('elephant')
zoo_after_elephant = zoo[:]

# index возвращает позицию с нуля, поэтому прибавляю 1: клетки считаются с единицы.
lion_cage = zoo.index('lion') + 1
lark_cage = zoo.index('lark') + 1

# НОВОЕ ТРЕБОВАНИЕ: добавить новое животное в середину списка
# и вывести его индекс.
# Новое животное ставлю ровно в середину списка.
new_animal = 'tiger'
middle = len(zoo) // 2
zoo.insert(middle, new_animal)
zoo_after_middle = zoo[:]
# Индекс нового животного (с нуля) и номер его клетки (с единицы).
new_index = zoo.index(new_animal)
new_cage = new_index + 1


def main():
    # Печатаю три состояния списка, а затем номера клеток.
    print(zoo_after_bear)
    print(zoo_after_birds)
    print(zoo_after_elephant)
    print(lion_cage)
    print(lark_cage)
    print(zoo_after_middle)
    print(new_index)
    print(new_cage)


if __name__ == '__main__':
    main()
