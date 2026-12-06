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


def main():
    # Печатаю три состояния списка, а затем номера клеток.
    print(zoo_after_bear)
    print(zoo_after_birds)
    print(zoo_after_elephant)
    print(lion_cage)
    print(lark_cage)


if __name__ == '__main__':
    main()
