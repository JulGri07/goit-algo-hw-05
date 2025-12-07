def rabin_karp_search(text, pattern, base=256, mod=101):
    n = len(text)
    m = len(pattern)

    if m == 0:
        return 0
    if m > n:
        return -1

    hpattern = 0
    htext = 0
    h = 1

    for _ in range(m - 1):
        h = (h * base) % mod

    for i in range(m):
        hpattern = (base * hpattern + ord(pattern[i])) % mod
        htext = (base * htext + ord(text[i])) % mod

    for i in range(n - m + 1):
        # якщо хеші збіглися — перевіряємо підрядок
        if hpattern == htext and text[i:i+m] == pattern:
            return i

        # переобчислення хешу "вікна"
        if i < n - m:
            htext = (base * (htext - ord(text[i]) * h) + ord(text[i + m])) % mod
            if htext < 0:
                htext += mod

    return -1