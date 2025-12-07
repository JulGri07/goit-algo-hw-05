def binary_search_with_upper_bound(arr, target):
    """
    Виконує двійковий пошук у відсортованому масиві чисел.
    
    Повертає кортеж:
        (iterations, upper_bound)
    
    де:
        iterations   — кількість ітерацій циклу while,
        upper_bound  — найменший елемент, який >= target,
                        або None, якщо такого елемента немає.
    """
    left = 0
    right = len(arr) - 1
    iterations = 0
    upper_bound = None

    while left <= right:
        iterations += 1
        mid = (left + right) // 2
        mid_value = arr[mid]

        if mid_value >= target:
            upper_bound = mid_value
            right = mid - 1   # шукаємо менше значення зліва
        else:
            left = mid + 1

    return iterations, upper_bound


# Для перевірки вручну
if __name__ == "__main__":
    arr = [0.5, 1.2, 2.8, 3.3, 4.4, 5.9]

    print(binary_search_with_upper_bound(arr, 3.0))  # (ітерації, 3.3)
    print(binary_search_with_upper_bound(arr, 4.4))  # (ітерації, 4.4)
    print(binary_search_with_upper_bound(arr, 6.0))  # (ітерації, None)