def function1(x):
    """
    Проверяет, является ли число x простым
    Возвращает 1, если простое, иначе 0

    :param x: Натуральное число

    :return: 1 - Число просто, иначе - 0
    """
    if x < 2:
        return 0

    def is_prime(divisor):
        if divisor * divisor > x:
            return 1
        if x % divisor == 0:
            return 0
        return is_prime(divisor + 1)

    return is_prime(2)

print(function1(15))
