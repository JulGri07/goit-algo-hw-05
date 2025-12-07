from binary_search import binary_search_with_upper_bound

arr = [0.5, 1.2, 2.8, 3.3, 4.4, 5.9]

print("\n--- Test 1: значення є в масиві ---")
print("target=3.3 →", binary_search_with_upper_bound(arr, 3.3))

print("\n--- Test 2: беремо елемент між значеннями ---")
print("target=3.0 →", binary_search_with_upper_bound(arr, 3.0))  # повинно знайти 3.3

print("\n--- Test 3: target більший за всі елементи ---")
print("target=10 →", binary_search_with_upper_bound(arr, 10))  # upper_bound=None

print("\n--- Test 4: шукаємо мінімальне значення ---")
print("target=0.1 →", binary_search_with_upper_bound(arr, 0.1))  # upper_bound=0.5

print("\n--- Test 5: значення на межі масиву ---")
print("target=5.9 →", binary_search_with_upper_bound(arr, 5.9))