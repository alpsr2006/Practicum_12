def sum_progress(a1,r,n):
    """
    Находит сумму n членов арифметической прогрессии

    :param a1: первый член прогрессии
    :param r: разность прогрессии
    :param n: номер члена

    :return: Сумму арифметической прогрессии
    """
    if n == 1:
        return a1

    return sum_progress(a1,r,n - 1) + (a1 + (n - 1) * r)

print(sum_progress(1,2,3))