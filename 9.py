def combin(n,k):
    """
    Рекурсивно вычисляет число сочетаний C(n, k)

    :param n: Общее количество элементов (n >= 0)
    :param k: Количество выбираемых элементов (0 <= k <= n)

    :return: C(n, k) = n! / (k! * (n - k)!)
    """
    if k == 0 or k == n:
        return 1

    return combin(n - 1, k - 1) + combin(n - 1, k)

print(combin(5,2))