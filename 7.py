def nod(a,b):
    """
    Рекурсивно вычисляет НОД чисел a и b

    :params a,b: натуральные числа

    :return: НОД(a, b)
    """
    if b == 0:
        return a

    return nod(b, a % b)

print(nod(350,18))