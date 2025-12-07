def boyer_moore_search(text, pattern):
    if pattern == "":
        return 0

    m = len(pattern)
    n = len(text)

    # Таблиця зміщень (bad character rule)
    skip = {pattern[i]: m - i - 1 for i in range(m - 1)}

    i = m - 1  # індекс текста

    while i < n:
        j = m - 1
        k = i

        while j >= 0 and text[k] == pattern[j]:
            j -= 1
            k -= 1
        
        if j == -1:
            return k + 1  # знайдено

        i += skip.get(text[i], m)

    return -1