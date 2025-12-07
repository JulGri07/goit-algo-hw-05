# TASK-2 — Двійковий пошук з верхньою межею


## Реалізований функціонал

- алгоритм працює за `O(log n)`
- повертає **кортеж `(iterations, upper_bound)`**
- `upper_bound` = найменший елемент масиву, який ≥ target
- якщо такого немає → `upper_bound = None`

---

## Приклади використання

```python
arr = [0.5, 1.2, 2.8, 3.3, 4.4, 5.9]

binary_search_with_upper_bound(arr, 3.0)
# → (ітерації, 3.3)

binary_search_with_upper_bound(arr, 4.4)
# → (ітерації, 4.4) — точне попадання

binary_search_with_upper_bound(arr, 6.0)
# → (ітерації, None)