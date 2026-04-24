def simmetr(s, i, j):
    """
    Проверяет, является ли симметричной часть строки s
    с i-го по j-й символ (включительно)

    :param s:
    :param i:
    :param j:

    :return: True или False
    """

    def helper(left, right):
        if left >= right:
            return True
        if s[left] != s[right]:
            return False
        return helper(left + 1, right - 1)

    return helper(i-1, j-1)

print(simmetr("radar", 1, 5))
print(simmetr("hello", 1, 5))
