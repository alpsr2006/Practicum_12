def ten_to_bin(x):
    """
    Рекурсивно выводит натуральное число x
    из десятичной системы в двоичную

    :param x: Натуральное число

    :return: Строку с двоичным представлением числом
    """
    if x == 0:
        return "0"
    if x == 1:
        return "1"

    return ten_to_bin(x // 2) + str(x % 2)

ten_bin = ten_to_bin(1000)
print(ten_bin)