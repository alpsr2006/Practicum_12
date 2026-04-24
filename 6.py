def degree5(n):
    """
    Рекурсивно определяет степень числа 5

    :param n: Натуральное число
    
    :return: Степень 5
    """
    if n == 1:
        return 0

    if n < 1 or n % 5 != 0:
        return -1

    deg_5 = degree5(n//5)

    if deg_5 == -1:
        return -1

    return deg_5 + 1

print(degree5(125))