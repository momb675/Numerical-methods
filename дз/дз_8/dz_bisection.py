import math
import matplotlib.pyplot as plt

def bisection(f, a, b, eps=1e-6, max_iter=200):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError(f"Нет смены знака на [{a}, {b}]: f(a)={fa}, f(b)={fb}")
    journal = []
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        length = b - a
        journal.append({"iter": k, "a": a, "b": b, "c": c, "f(c)": fc, "length": length})
        if fc == 0:
            return c, journal, "f_zero"
        if length < eps:
            return c, journal, "ok"
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc
    return c, journal, "max_iter"

def print_journal(journal, title=""):
    if title: print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'a':>10} | {'b':>10} | {'c':>10} | {'f(c)':>12} | {'b-a':>10}")
    print("-" * 65)
    for row in journal:
        print(f"{row['iter']:>3} | {row['a']:>10.6f} | {row['b']:>10.6f} | {row['c']:>10.6f} | {row['f(c)']:>12.3e} | {row['length']:>10.2e}")

# ЗАДАЧА 1. Базовая бисекция
print("="*60)
print("ЗАДАЧА 1: f(x) = x^3 - 2x - 5, [2, 3]")
print("="*60)
f1 = lambda x: x**3 - 2*x - 5
print(f"f(2) = {f1(2)}")
print(f"f(3) = {f1(3)}")

root1, j1, s1 = bisection(f1, 2, 3, eps=1e-6)
print_journal(j1, "Журнал итераций (eps=1e-6)")
print(f"\nКорень: {root1:.10f}")
print(f"|f(root)| = {abs(f1(root1)):.2e} (должно быть < 1e-6)")

# ЗАДАЧА 2. Все корни на отрезке
print("\n" + "="*60)
print("ЗАДАЧА 2: f(x) = x^3 - 4x, [-3, 3]")
print("="*60)
f2 = lambda x: x**3 - 4*x

# 1. График (построим таблицу с шагом 0.5 для вывода и сам график)
print("Таблица значений (шаг 0.5):")
print(f"{'x':>5} | {'f(x)':>8}")
print("-" * 15)
for i in range(-6, 7):
    x = i * 0.5
    print(f"{x:>5.1f} | {f2(x):>8.2f}")

xs = [i*0.1 for i in range(-30, 31)]
ys = [f2(x) for x in xs]
plt.figure()
plt.plot(xs, ys)
plt.axhline(0, color='black')
plt.title("f(x) = x^3 - 4x")
plt.grid()
plt.show()

# 2. Локализация (корни -2, 0, 2)
intervals = [(-3, -1), (-1, 1), (1, 3)]
exact_roots = [-2, 0, 2]

print(f"\n{'Интервал':<12} | {'Корень (числ)':<15} | {'Корень (аналит)':<15} | {'|d|':>10} | {'Итераций':>8}")
print("-" * 70)
for i, (a, b) in enumerate(intervals):
    root, j, _ = bisection(f2, a, b, eps=1e-8)
    x_exact = exact_roots[i]
    delta = abs(root - x_exact)
    print(f"[{a}, {b}]".ljust(12) + f" | {root:<15.8f} | {x_exact:<15} | {delta:>10.2e} | {len(j):>8}")

# 3. Бисекция на всем отрезке [-3, 3]
print("\nБисекция на всем отрезке [-3, 3]:")
try:
    root_whole, j_whole, _ = bisection(f2, -3, 3, eps=1e-8)
    print(f"Найден корень: {root_whole:.8f} (итераций: {len(j_whole)})")
except ValueError as e:
    print(f"Ошибка: {e}")

# ЗАДАЧА 3. Влияние точности
print("\n" + "="*60)
print("ЗАДАЧА 3: f(x) = e^x - 3x, [0, 1]")
print("="*60)
f3 = lambda x: math.exp(x) - 3*x
print(f"f(0) = {f3(0):.4f}")
print(f"f(1) = {f3(1):.4f}")

eps_list = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
iters_list = []

print(f"\n{'eps':>8} | {'Итераций':>8} | {'Длина интервала':>15} | {'|f(root)|':>12}")
print("-" * 50)
for eps in eps_list:
    root, j, _ = bisection(f3, 0, 1, eps=eps)
    final_len = j[-1]['length']
    print(f"{eps:>8.0e} | {len(j):>8} | {final_len:>15.2e} | {abs(f3(root)):>12.2e}")
    iters_list.append(len(j))

# График
plt.figure()
plt.semilogx(eps_list, iters_list, marker='o')
plt.title("Зависимость числа итераций от точности eps")
plt.xlabel("eps")
plt.ylabel("Итераций")
plt.grid()
plt.show()