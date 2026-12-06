import math
import matplotlib.pyplot as plt

def newton(f, df, x0, eps=1e-10, max_iter=100):
    journal = []
    x = x0
    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            return x, journal, "zero_derivative"
        x_new = x - fx / dfx
        journal.append({"iter": k, "x": x, "f(x)": fx, "df": dfx, "x_new": x_new, "step": abs(x_new - x)})
        if abs(x_new - x) < eps or abs(fx) < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"

def secant(f, x0, x1, eps=1e-10, max_iter=100):
    journal = []
    x_prev, x_curr = x0, x1
    f_prev, f_curr = f(x_prev), f(x_curr)
    for k in range(1, max_iter + 1):
        if f_curr - f_prev == 0:
            return x_curr, journal, "zero_denominator"
        x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        journal.append({"iter": k, "x_prev": x_prev, "x_curr": x_curr, "f_curr": f_curr, "x_new": x_new, "step": abs(x_new - x_curr)})
        if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
            return x_new, journal, "ok"
        x_prev, f_prev = x_curr, f_curr
        x_curr = x_new
        f_curr = f(x_curr)
    return x_curr, journal, "max_iter"

def bisection(f, a, b, eps=1e-10, max_iter=200):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Нет смены знака")
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        if fc == 0 or (b - a) < eps:
            return c, k
        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc
    return c, max_iter

def print_journal_newton(journal, title=""):
    if title: print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'x':>14} | {'f(x)':>14} | {'df(x)':>14} | {'шаг':>10}")
    print("-" * 70)
    for row in journal:
        print(f"{row['iter']:>3} | {row['x']:>14.10f} | {row['f(x)']:>14.3e} | {row['df']:>14.3e} | {row['step']:>10.2e}")

def print_journal_secant(journal, title=""):
    if title: print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'x_prev':>14} | {'x_curr':>14} | {'f_curr':>14} | {'шаг':>10}")
    print("-" * 70)
    for row in journal:
        print(f"{row['iter']:>3} | {row['x_prev']:>14.10f} | {row['x_curr']:>14.10f} | {row['f_curr']:>14.3e} | {row['step']:>10.2e}")

# ЗАДАЧА 1
print("ЗАДАЧА 1: f(x) = x^3 - 2x - 5")
f1 = lambda x: x**3 - 2*x - 5
df1 = lambda x: 3*x**2 - 2

# График
xs = [i*0.1 for i in range(-10, 31)]
ys = [f1(x) for x in xs]
plt.figure()
plt.plot(xs, ys)
plt.axhline(0, color='black')
plt.title("f(x) = x^3 - 2x - 5")
plt.grid()
plt.show()

# Решения (интервал [2, 3])
root_b, n_b = bisection(f1, 2, 3, eps=1e-10)
root_n, j_n, _ = newton(f1, df1, 2.0, eps=1e-10)
root_s, j_s, _ = secant(f1, 2.0, 3.0, eps=1e-10)

print_journal_newton(j_n, "Ньютон (x0=2.0)")
print_journal_secant(j_s, "Секущие (x0=2.0, x1=3.0)")

print(f"\n{'Метод':<12} | {'Корень':<15} | {'Итераций':>8}")
print("-" * 42)
print(f"{'Бисекция':<12} | {root_b:<15.10f} | {n_b:>8}")
print(f"{'Секущие':<12} | {root_s:<15.10f} | {len(j_s):>8}")
print(f"{'Ньютон':<12} | {root_n:<15.10f} | {len(j_n):>8}")

# ЗАДАЧА 2
print("ЗАДАЧА 2: f(x) = x^3 - 2x + 2")
f2 = lambda x: x**3 - 2*x + 2
df2 = lambda x: 3*x**2 - 2

# График
xs = [i*0.1 for i in range(-30, 31)]
ys = [f2(x) for x in xs]
plt.figure()
plt.plot(xs, ys)
plt.axhline(0, color='black')
plt.title("f(x) = x^3 - 2x + 2")
plt.grid()
plt.show()

# 2. Ньютон с x0 = 0 (застрянет)
print("\n--- Ньютон с x0=0 (расходится) ---")
root_n0, j_n0, stat_n0 = newton(f2, df2, 0.0, eps=1e-10, max_iter=10)
print_journal_newton(j_n0, "Ньютон (x0=0)")

# 3. Ньютон с x0 = -2
root_n2, j_n2, _ = newton(f2, df2, -2.0, eps=1e-10)

# 4. Секущие с -2, -1
root_s2, j_s2, _ = secant(f2, -2.0, -1.0, eps=1e-10)

# 5. Бисекция на [-2, -1]
root_b2, n_b2 = bisection(f2, -2.0, -1.0, eps=1e-10)

print(f"\n{'Метод':<12} | {'Старт':<10} | {'Корень':<15} | {'Итераций':>8}")
print("-" * 54)
print(f"{'Ньютон':<12} | {'0':<10} | {'расходится':<15} | {len(j_n0):>8}")
print(f"{'Ньютон':<12} | {'-2':<10} | {root_n2:<15.10f} | {len(j_n2):>8}")
print(f"{'Секущие':<12} | {'-2,-1':<10} | {root_s2:<15.10f} | {len(j_s2):>8}")
print(f"{'Бисекция':<12} | {'[-2,-1]':<10} | {root_b2:<15.10f} | {n_b2:>8}")

# ЗАДАЧА 3
print("ЗАДАЧА 3: f(x) = cos(x) - kx")

def f3(x, k): return math.cos(x) - k * x
def df3(x, k): return -math.sin(x) - k

# 1. Для k = 0.5 (три метода)
print("\n--- k = 0.5, интервал [0, 2] ---")
k = 0.5
root_b3, n_b3 = bisection(lambda x: f3(x, k), 0, 2, eps=1e-10)
root_n3, j_n3, _ = newton(lambda x: f3(x, k), lambda x: df3(x, k), 0.0, eps=1e-10)
root_s3, j_s3, _ = secant(lambda x: f3(x, k), 0.0, 2.0, eps=1e-10)

print(f"{'Метод':<12} | {'Корень':<15} | {'Итераций':>8}")
print("-" * 42)
print(f"{'Бисекция':<12} | {root_b3:<15.10f} | {n_b3:>8}")
print(f"{'Секущие':<12} | {root_s3:<15.10f} | {len(j_s3):>8}")
print(f"{'Ньютон':<12} | {root_n3:<15.10f} | {len(j_n3):>8}")

# 2. Для k = 1, 2, 5 (только Ньютон)
print(f"\n{'k':>3} | {'Корень':<15} | {'Итераций Ньютона':>16}")
print("-" * 42)
for k_val in [0.5, 1, 2, 5]:
    # Локализация для каждого k (корень лежит в [0, 2])
    r, j, _ = newton(lambda x: f3(x, k_val), lambda x: df3(x, k_val), 0.5, eps=1e-10)
    print(f"{k_val:>3} | {r:<15.10f} | {len(j):>16}")

# 3. Влияние eps для k = 0.5
print(f"\n{'eps':>8} | {'Итераций':>8} | {'Факт. ошибка':>12}")
print("-" * 35)
root_exact = root_n3  # используем как эталон
for eps_val in [1e-4, 1e-8, 1e-12]:
    r, j, _ = newton(lambda x: f3(x, 0.5), lambda x: df3(x, 0.5), 0.5, eps=eps_val)
    error = abs(r - root_exact)
    print(f"{eps_val:>8.0e} | {len(j):>8} | {error:>12.2e}")