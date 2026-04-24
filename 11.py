def ind_maxlist(a):
    """
    Рекурсивно находит максимальный элемент списка

    :param a: Список целых чисел

    :return: Максимальный элемент списка
    """
    if len(a) == 1:
        return 0

    max_ind = ind_maxlist(a[1:])

    if a[0] > a[max_ind + 1]:
        return 0

    return max_ind + 1

print(ind_maxlist([1,2,3,4,5,6,7,8,19,10,11,12,13,14,15]))