def mod_number(a,b):
    """
    Рекурсивно находит остаток от деления a на b

    :param a: делимое (натуральное число)
    :param b: делитель (натуральное число, b > 0)

    :return: Остаток от деления a на b
    """
    if a < b:
        return a

    return mod_number(a-b,b)

print(mod_number(13,8))