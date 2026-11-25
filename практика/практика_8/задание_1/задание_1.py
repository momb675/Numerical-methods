import math
import matplotlib.pyplot as plt
import sys

def bisection(f, a, b, eps=1e-9, max_iter=200):
    """Метод половинного деления с журналом итераций."""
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
    if title:
        print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'a':>12} | {'b':>12} | {'c':>12} | {'f(c)':>14} | {'b-a':>10}")
    print("-" * 80)
    for row in journal:
        print(f"{row['iter']:>3} | {row['a']:>12.6f} | {row['b']:>12.6f} | "
              f"{row['c']:>12.6f} | {row['f(c)']:>14.3e} | {row['length']:>10.2e}")

def f(x):
    return x**3 - 6*x**2 + 11*x - 6

# Построение графика 
xs = [i * 0.01 for i in range(0, 401)]
ys = [f(x) for x in xs]
plt.figure(figsize=(8, 5))
plt.plot(xs, ys, label="f(x)")
plt.axhline(0, color="black")
plt.axvline(1, color="red", linestyle="--")
plt.axvline(2, color="red", linestyle="--")
plt.axvline(3, color="red", linestyle="--")
plt.title("f(x) = x^3 - 6x^2 + 11x - 6")
plt.grid(True)
plt.savefig("plot_task1.png")
print("График сохранен в plot_task1.png")

# Запуск бисекции
intervals = [(0.5, 1.2), (1.5, 2.3), (2.5, 3.4)]

for i, (a, b) in enumerate(intervals, 1):
    # Перенаправляем вывод в файл
    f_out = open(f"journal_task1_root{i}.txt", "w", encoding="utf-8")
    old_stdout = sys.stdout
    sys.stdout = f_out
    
    root, j, s = bisection(f, a, b, eps=1e-9)
    print_journal(j, f"Корень {i}: f(x) = x^3 - 6x^2 + 11x - 6, [{a}, {b}]")
    print(f"Корень: {root:.12f}, f(root) = {f(root):.3e}, статус: {s}, итераций: {len(j)}")
    
    # Возвращаем вывод в консоль
    sys.stdout = old_stdout
    f_out.close()
    
    print(f"Корень {i}: {root:.12f} (сохранено в journal_task1_root{i}.txt, итераций: {len(j)})")

#Вывод таблицы в консоль
print("\n=== Сводная таблица ===")
print(f"{'Корень':>7} | {'n итер.':>8} | {'delta':>10} | {'delta_rel':>10} | {'теория n':>10}")
print("-" * 55)
for i, (a, b) in enumerate(intervals, 1):
    root, j, s = bisection(f, a, b, eps=1e-9)
    x_star = float(i)   
    delta = abs(root - x_star)
    rel = delta / x_star
    theory = math.log2((b - a) / 1e-9)
    print(f"{i:>7} | {len(j):>8} | {delta:>10.2e} | {rel:>10.2e} | {theory:>10.2f}")