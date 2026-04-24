def numbers(x):
    """
    Рекурсивно выводит цифры
    натурального числа x в обратном порядке

    :param x: Натуральное число

    :return: None
    """
    if 0 < x < 10:
        print(x)
        return

    print(x % 10)
    numbers(x//10)

numbers(1023)