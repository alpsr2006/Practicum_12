def count(a,b):
    """
    Подсчитывает количество квадратов, которые можно отсечь
    от прямоугольника a × b

    :param a: Натуральное число (длина)
    :param b: Натуральное число (ширина)

    :return: Количество квадратов
    """
    if a == 0 or b == 0:
        return 0

    if a == b:
        return 1

    if a > b:
        return 1 + count(a - b, b)
    
    else:
        return 1 + count(a, b - a)

print(count(13,5))
