import math
import sys

# --- Код Ньютона из PDF ---
def newton(f, df, x0, eps=1e-12, max_iter=100):
    journal = []
    x = x0
    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            return x, journal, "zero_derivative"
        x_new = x - fx / dfx
        journal.append({"iter": k, "x": x, "f(x)": fx, "f'(x)": dfx, "x_new": x_new, "step": abs(x_new - x)})
        if abs(x_new - x) < eps or abs(fx) < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"

# --- Код секущих из PDF ---
def secant(f, x0, x1, eps=1e-12, max_iter=100):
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

# --- Код бисекции из PDF (исправлен отступ) ---
def bisection(f, a, b, eps=1e-12, max_iter=200):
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
    return c, k

# --- Печать журналов (опечатки в f-строках из PDF исправлены) ---
def print_journal_newton(journal, title=""):
    if title: print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'x':>14} | {'f(x)':>14} | {'f\\'(x)':>14} | {'шаг':>10}")
    print("-" * 70)
    for row in journal:
        print(f"{row['iter']:>3} | {row['x']:>14.10f} | {row['f(x)']:>14.3e} | {row['f\\'(x)']:>14.3e} | {row['step']:>10.2e}")

def print_journal_secant(journal, title=""):
    if title: print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'x_prev':>14} | {'x_curr':>14} | {'f_curr':>14} | {'шаг':>10}")
    print("-" * 70)
    for row in journal:
        print(f"{row['iter']:>3} | {row['x_prev']:>14.10f} | {row['x_curr']:>14.10f} | {row['f_curr']:>14.3e} | {row['step']:>10.2e}")

# --- Маленькая функция для сохранения в txt (как в прошлый раз) ---
def save_to_file(filename, func_to_run):
    f_out = open(filename, "w", encoding="utf-8")
    old_stdout = sys.stdout
    sys.stdout = f_out
    func_to_run()
    sys.stdout = old_stdout
    f_out.close()

# ==========================================
# ЗАДАЧА 1: f(x) = x^3 - 2x + 2
# ==========================================
f1 = lambda x: x**3 - 2*x + 2
df1 = lambda x: 3*x**2 - 2

# 2. Ньютон с x0 = 0 (застрянет)
def run_n0():
    r, j, s = newton(f1, df1, x0=0.0)
    print_journal_newton(j, "Ньютон: x^3 - 2x + 2, x0 = 0.0")
    print(f"Статус: {s}, итераций: {len(j)}")
save_to_file("task1_newton_x0_0.txt", run_n0)

# 3. Ньютон с x0 = -2
def run_n2():
    r, j, s = newton(f1, df1, x0=-2.0)
    print_journal_newton(j, "Ньютон: x^3 - 2x + 2, x0 = -2.0")
    print(f"Корень: {r:.12f}, итераций: {len(j)}")
save_to_file("task1_newton_x0_-2.txt", run_n2)

# 4. Секущие
def run_sec():
    r, j, s = secant(f1, -2.0, -1.0)
    print_journal_secant(j, "Секущие: x^3 - 2x + 2, [-2, -1]")
    print(f"Корень: {r:.12f}, итераций: {len(j)}")
save_to_file("task1_secant.txt", run_sec)

# 5. Бисекция
root_b, n_b = bisection(f1, -2.0, -1.0)
print(f"Бисекция: корень = {root_b:.12f}, итераций = {n_b}")

# 6. Сравнение (ровно как в PDF, только с f1 и правильным подсчётом n_n, n_s)
root_n2, jn2, _ = newton(f1, df1, x0=-2.0)
root_s, js, _ = secant(f1, -2.0, -1.0)

print(f"\n{'Метод':<12} | {'Корень':<20} | {'Итераций':>10}")
print("-" * 48)
print(f"{'Бисекция':<12} | {root_b:<20.12f} | {n_b:>10}")
print(f"{'Секущие':<12} | {root_s:<20.12f} | {len(js):>10}")
print(f"{'Ньютон':<12} | {root_n2:<20.12f} | {len(jn2):>10}")