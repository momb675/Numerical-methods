import time
import numpy as np
import matplotlib.pyplot as plt

def measure(fn, x, repeat=3):
    """Замеряет время выполнения функции fn(x) (3 раза, берем минимум)."""
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn(x)
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best

def print_result(name, t_loop, t_numpy, extra_info=""):
    speedup = t_loop / t_numpy
    print(f"  {name:20s} | цикл: {t_loop*1000:8.2f} мс | NumPy: {t_numpy*1000:8.2f} мс | Ускорение: {speedup:5.1f}x {extra_info}")

rng = np.random.default_rng(42)

# ЗАДАЧА 1. Сумма массива
print("\n")
print("ЗАДАЧА 1. Сумма массива")

n_values = [10**5, 10**6, 10**7]
speedups_1 = []

def loop_sum(arr):
    total = 0.0
    for x in arr:
        total += x
    return total

print(f"{'n':>10} | {'цикл (мс)':>12} | {'NumPy (мс)':>12} | {'Ускорение':>10}")
print("-" * 55)
for n in n_values:
    a = rng.normal(size=n)
    r_loop, t_loop = measure(loop_sum, a)
    r_np, t_np = measure(lambda x: x.sum(), a)
    speedup = t_loop / t_np
    speedups_1.append(speedup)
    print(f"{n:>10} | {t_loop*1000:>12.2f} | {t_np*1000:>12.2f} | {speedup:>10.1f}x")

# График для Задачи 1
plt.figure(figsize=(8, 5))
plt.plot(n_values, speedups_1, marker='o', color='crimson', linewidth=2)
plt.xscale('log')
plt.xlabel("Размер массива n (лог. шкала)")
plt.ylabel("Ускорение (раз)")
plt.title("Зависимость ускорения NumPy от размера массива (Сумма)")
plt.grid(True, alpha=0.3)
plt.show()

# ЗАДАЧА 2. Среднее и стандартное отклонение
print("\n")
print("ЗАДАЧА 2. Среднее и std")

a = rng.normal(size=10**6)
def loop_mean_std(arr):
    n = len(arr)
    s = 0.0
    for x in arr: s += x
    mean = s / n
    var = 0.0
    for x in arr: var += (x - mean)**2
    return mean, (var / n)**0.5

r_l, t_l = measure(loop_mean_std, a)
r_n, t_n = measure(lambda x: (x.mean(), x.std()), a)
print_result("Среднее + std", t_l, t_n, f"| Совпадает: {np.allclose(r_l, r_n, atol=1e-12)}")

print("\n")
print("ЗАДАЧА 3. y = sin(x) + x^2")

import math
def loop_transform(arr):
    res = [0.0] * len(arr)
    for i, x in enumerate(arr):
        res[i] = math.sin(x) + x * x
    return res

r_l, t_l = measure(loop_transform, a)
r_n, t_n = measure(lambda x: np.sin(x) + x**2, a)
print_result("sin(x) + x^2", t_l, t_n, f"| Совпадает: {np.allclose(r_l, r_n)}")

print("\n")
print("ЗАДАЧА 4. Clipping (0, 1)")

def loop_clip(arr):
    res = [0.0] * len(arr)
    for i, x in enumerate(arr):
        if x < 0: res[i] = 0.0
        elif x > 1: res[i] = 1.0
        else: res[i] = x
    return res

r_l, t_l = measure(loop_clip, a)
r_n, t_n = measure(lambda x: np.clip(x, 0, 1), a)
changed = np.sum((a < 0) | (a > 1))
print_result("Clipping", t_l, t_n, f"| Изменено эл-тов: {changed}")

print("\n")
print("ЗАДАЧА 5. Сумма по строкам матрицы")

m = rng.normal(size=(10**5, 10))
def loop_sum_rows(mat):
    result = [0.0] * mat.shape[0]
    for i in range(mat.shape[0]):
        s = 0.0
        for j in range(mat.shape[1]):
            s += mat[i, j]
        result[i] = s
    return result

r_l, t_l = measure(loop_sum_rows, m)
r_n, t_n = measure(lambda x: x.sum(axis=1), m)
print_result("Сумма по строкам", t_l, t_n)

print("\n")
print("ЗАДАЧА 6. Нормировка по столбцам")

def loop_norm(mat):
    n, k = mat.shape
    means = [0.0] * k
    for j in range(k):
        s = 0.0
        for i in range(n): s += mat[i, j]
        means[j] = s / n
    res = np.zeros_like(mat)
    for i in range(n):
        for j in range(k):
            res[i, j] = mat[i, j] - means[j]
    return res

r_l, t_l = measure(loop_norm, m)
r_n, t_n = measure(lambda x: x - x.mean(axis=0), m)
print_result("Нормировка", t_l, t_n)

print("\n")
print("ЗАДАЧА 7. Максимум и argmax")

def loop_max(arr):
    max_val = arr[0]
    max_idx = 0
    for i in range(1, len(arr)):
        if arr[i] > max_val:
            max_val = arr[i]
            max_idx = i
    return max_val, max_idx

r_l, t_l = measure(loop_max, a)
r_n, t_n = measure(lambda x: (x.max(), x.argmax()), a)
print_result("Max + argmax", t_l, t_n)

print("\n")
print("ЗАДАЧА 8. Фильтрация (x > 0)")

def loop_filter(arr):
    return [x for x in arr if x > 0]

r_l, t_l = measure(loop_filter, a)
r_n, t_n = measure(lambda x: x[x > 0], a)
print_result("Фильтрация", t_l, t_n, f"| Найдено: {len(r_n)}")

print("\n")
print("ЗАДАЧА 9. Замена отрицательных на модуль")

def loop_abs_inplace(arr):
    for i in range(len(arr)):
        if arr[i] < 0: arr[i] = -arr[i]

a_copy_loop = a.copy()
r_l, t_l = measure(loop_abs_inplace, a_copy_loop)

a_copy_np = a.copy()
def numpy_abs_inplace(arr):
    arr[arr < 0] *= -1
r_n, t_n = measure(numpy_abs_inplace, a_copy_np)
print_result("Замена на модуль", t_l, t_n)

print("\n")
print("ЗАДАЧА 10. Комбинированная маска (-1 < x < 1)")

def loop_comb_mask(arr):
    return [x for x in arr if -1 < x < 1]

r_l, t_l = measure(loop_comb_mask, a)
r_n, t_n = measure(lambda x: x[(x > -1) & (x < 1)], a)
print_result("Маска -1<x<1", t_l, t_n, f"| Найдено: {len(r_n)}")