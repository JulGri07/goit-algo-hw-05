import timeit
from boyer_moore import boyer_moore_search
from kmp import kmp_search
from rabin_karp import rabin_karp_search


def measure(algorithm, text, pattern, repeat=10):
    return timeit.timeit(lambda: algorithm(text, pattern), number=repeat)


if __name__ == "__main__":
    # Завантажуємо тексти
    with open("article1.txt", "r", encoding="utf-8") as f:
        text1 = f.read()

    with open("article2.txt", "r", encoding="utf-8") as f:
        text2 = f.read()

    # Вибір підрядків для пошуку
    existing1 = text1[200:230]      # гарантовано існує
    fake1 = "qzxqzxqzx12345"        # вигаданий рядок

    existing2 = text2[400:430]
    fake2 = "blablablablabla12345"

    algorithms = [
        ("Boyer-Moore", boyer_moore_search),
        ("KMP", kmp_search),
        ("Rabin-Karp", rabin_karp_search)
    ]

    print("\n==== ARTICLE 1 ====")
    for name, algo in algorithms:
        t_exist = measure(algo, text1, existing1)
        t_fake = measure(algo, text1, fake1)
        print(f"{name}: існуючий={t_exist:.6f}s | вигаданий={t_fake:.6f}s")

    print("\n==== ARTICLE 2 ====")
    for name, algo in algorithms:
        t_exist = measure(algo, text2, existing2)
        t_fake = measure(algo, text2, fake2)
        print(f"{name}: існуючий={t_exist:.6f}s | вигаданий={t_fake:.6f}s")

    print("\nПеренесіть ці значення у файл RESULTS.md")