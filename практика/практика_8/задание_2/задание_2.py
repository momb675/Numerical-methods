import math
import matplotlib.pyplot as plt
import sys

def bisection(f, a, b, eps=1e-9, max_iter=200):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Нет смены знака")
    journal = []
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        length = b - a
        journal.append({"iter": k, "a": a, "b": b, "c": c, "f(c)": fc, "length": length})
        if fc == 0: return c, journal, "f_zero"
        if length < eps: return c, journal, "ok"
        if fa * fc < 0:
            b = c; fb = fc
        else:
            a = c; fa = fc
    return c, journal, "max_iter"

def print_journal(journal, title=""):
    if title: print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'a':>12} | {'b':>12} | {'c':>12} | {'f(c)':>14} | {'b-a':>10}")
    print("-" * 80)
    for row in journal:
        print(f"{row['iter']:>3} | {row['a']:>12.6f} | {row['b']:>12.6f} | "
              f"{row['c']:>12.6f} | {row['f(c)']:>14.3e} | {row['length']:>10.2e}")

def f_k(x, k):
    return math.cos(x) - k * x

# 1. Журнал для k = 0.5
f_out = open("journal_task2_k05.txt", "w", encoding="utf-8")
old_stdout = sys.stdout
sys.stdout = f_out
root, j, s = bisection(lambda x: f_k(x, 0.5), 0, 2, eps=1e-9)
print_journal(j, "f(x) = cos(x) - 0.5x, [0, 2]")
print(f"Корень: {root:.12f}, f(root) = {f_k(root, 0.5):.3e}, итераций: {len(j)}")
sys.stdout = old_stdout
f_out.close()
print("Журнал для k=0.5 сохранен в journal_task2_k05.txt")

# 2. Таблица для k = 1, 2, 5
print("\n=== Таблица для k = 1, 2, 5 ===")
print(f"{'k':>3} | {'Корень':>12} | {'n итер.':>8} | {'|f(root)|':>10}")
print("-" * 45)
for k in [1, 2, 5]:
    root, j, s = bisection(lambda x: f_k(x, k), 0, 2, eps=1e-9)
    print(f"{k:>3} | {root:>12.8f} | {len(j):>8} | {abs(f_k(root, k)):>10.2e}")

# 3. График зависимости корня от k
ks = [0.1 * i for i in range(1, 101)] # от 0.1 до 10
roots = []
for k in ks:
    r, _, _ = bisection(lambda x: f_k(x, k), 0, 2, eps=1e-12)
    roots.append(r)

plt.figure()
plt.plot(ks, roots)
plt.title("Зависимость корня от k")
plt.xlabel("k")
plt.ylabel("Корень")
plt.grid()
plt.savefig("plot_task2_root_vs_k.png")
print("График корня от k сохранен в plot_task2_root_vs_k.png")

# 4. Таблица для eps
print("\n=== Влияние eps (k = 0.5) ===")
print(f"{'eps':>8} | {'n итер.':>8} | {'факт. ошибка':>12} | {'теория':>8}")
print("-" * 45)
x_ref, _, _ = bisection(lambda x: f_k(x, 0.5), 0, 2, eps=1e-15) # эталон
iters_eps = []
for eps in [1e-3, 1e-6, 1e-9, 1e-12]:
    r, j, _ = bisection(lambda x: f_k(x, 0.5), 0, 2, eps=eps)
    error = abs(r - x_ref)
    theory = math.log2(2 / eps)
    print(f"{eps:>8.0e} | {len(j):>8} | {error:>12.2e} | {theory:>8.2f}")
    iters_eps.append(len(j))

# График итераций от eps
eps_vals = [1e-3, 1e-6, 1e-9, 1e-12]
plt.figure()
plt.semilogx(eps_vals, iters_eps, marker='o')
plt.title("Зависимость итераций от eps")
plt.xlabel("eps")
plt.ylabel("Итерации")
plt.grid()
plt.savefig("plot_task2_iter_vs_eps.png")
print("График итераций от eps сохранен в plot_task2_iter_vs_eps.png")

# 5. Случай k = 0
print("\n=== Случай k = 0 (cos(x) = 0) ===")
try:
    root0, j0, _ = bisection(lambda x: f_k(x, 0), 0, 2, eps=1e-9)
    print(f"Бисекция работает! Корень: {root0:.12f} (это pi/2)")
except ValueError:
    print("Ошибка: нет смены знака")