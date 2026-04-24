def ten_to_n(x, n):
    """
    Переводит число x из десятичной системы в n-ричную (2 ≤ n ≤ 16)
    Рекурсивный алгоритм

    :param x: Натуральное число
    :param n: Система счисления

    :return: Число, переведённое в n-ричную систему счисления
    """
    digits = "0123456789ABCDEF"

    if x < n:
        return digits[x]

    return ten_to_n(x // n, n) + digits[x % n]


print(ten_to_n(255, 16))  # "FF"
print(ten_to_n(42, 2))  # "101010"
print(ten_to_n(100, 8))  # "144"
