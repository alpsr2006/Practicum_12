def progress(a1,r,n):
    """
    Рекурсивно находит n-й член арифметической прогрессии
    
    :param a1: первый член прогрессии
    :param r: разность прогрессии
    :param n: номер члена

    :return: n-й член арифметической прогрессии
    """
    if n == 1:
        return a1

    return progress(a1,r,n-1) + r

print(progress(1,2,3))