import numpy as np
import matplotlib.pyplot as plt

def jacobi(A, b, x0=None, eps=1e-8, max_iter=1000, verbose=False):
    """
    Метод Якоби для решения Ax = b.
    Возвращает: (x, journal, status)
      x       — найденное приближение
      journal — список записей {iter, residual, step}
      status  — 'ok' | 'max_iter' | 'diverged'
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)
    x = np.zeros(n) if x0 is None else np.array(x0, dtype=float)

    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули — метод Якоби неприменим")

    journal = []
    prev_residual = None

    for k in range(1, max_iter + 1):
        x_new = (b - A @ x + diag * x) / diag
        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)
        journal.append({"iter": k, "residual": residual, "step": step})

        if verbose:
            print(f"iter {k:3d}: residual = {residual:.3e}, step = {step:.3e}")

        if prev_residual is not None and residual > 1e6 * prev_residual:
            return x_new, journal, "diverged"
        prev_residual = residual

        if step < eps or residual < eps:
            return x_new, journal, "ok"
        x = x_new

    return x, journal, "max_iter"


def check_diag_dominance(A, name=""):
    """Проверка строгого диагонального преобладания по строкам."""
    A = np.asarray(A, dtype=float)
    n = len(A)
    ok_all = True
    if name:
        print(f"\n--- Проверка диагонального преобладания: {name} ---")
    print(f"{'строка':>6} | {'|a_ii|':>10} | {'сумма ост.':>12} | {'доминирует?':>12}")
    print("-" * 50)
    for i in range(n):
        diag = abs(A[i, i])
        off = np.sum(np.abs(A[i])) - diag
        ok = diag > off
        if not ok:
            ok_all = False
        print(f"{i+1:>6} | {diag:>10.4f} | {off:>12.4f} | {'OK' if ok else 'НЕТ':>12}")
    return ok_all


print("ЗАДАЧА 1. Уравнение Пуассона (модель теплопроводности)")

def build_poisson(n):
    """Строит матрицу A и вектор b для -u'' = 1, u(0)=u(1)=0."""
    h = 1.0 / (n + 1)
    main_diag = 2.0 / (h * h)
    off_diag = -1.0 / (h * h)
    A = np.zeros((n, n))
    for i in range(n):
        A[i, i] = main_diag
        if i > 0:
            A[i, i - 1] = off_diag
        if i < n - 1:
            A[i, i + 1] = off_diag
    b = np.ones(n)  # f(x) = 1
    return A, b, h

results_n = []

for n in [20, 50]:
    print(f"\n--- n = {n} ---")
    A, b, h = build_poisson(n)
    ok = check_diag_dominance(A, f"n={n}")
    print(f"Строгое диагональное преобладание: {ok}")

    x, journal, status = jacobi(A, b, eps=1e-8, max_iter=5000)
    n_iter = len(journal)
    print(f"Статус: {status}, итераций: {n_iter}")

    # Точное решение в узлах
    x_nodes = np.linspace(h, 1 - h, n)
    u_exact = x_nodes * (1 - x_nodes) / 2.0
    max_err = np.max(np.abs(x - u_exact))
    print(f"Макс. ошибка относительно точного решения: {max_err:.3e}")

    results_n.append((n, n_iter, max_err))

    # Графики для n=20 (и для n=50 сохраним, но покажем отдельно)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    axes[0].plot(x_nodes, u_exact, 'k-', lw=2, label='Точное u(x)')
    axes[0].plot(x_nodes, x, 'ro', markersize=5, label='Якоби')
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("u(x)")
    axes[0].set_title(f"Решение уравнения Пуассона (n={n})")
    axes[0].grid(True, alpha=0.3)
    axes[0].legend()

    iters = [r["iter"] for r in journal]
    residuals = [r["residual"] for r in journal]
    steps = [r["step"] for r in journal]
    axes[1].semilogy(iters, residuals, 'o-', color='steelblue', lw=2, label='невязка')
    axes[1].semilogy(iters, steps, 's--', color='crimson', lw=1.5, label='шаг')
    axes[1].set_xlabel("Итерация")
    axes[1].set_ylabel("Норма (log)")
    axes[1].set_title(f"Сходимость Якоби (n={n})")
    axes[1].grid(True, alpha=0.3)
    axes[1].legend()

    plt.tight_layout()
    plt.show()

print(f"\n{'n':>4} | {'итераций':>10} | {'макс. ошибка':>14}")
print("-" * 35)
for n, it, err in results_n:
    print(f"{n:>4} | {it:>10} | {err:>14.3e}")


print("ЗАДАЧА 2. Перестановка строк и начальное приближение")

A2 = np.array([
    [1, 2, -3, 1],
    [4, -1, 1, 2],
    [2, 3, 1, -1],
    [1, -2, 3, 5]
], dtype=float)
b2 = np.array([5, 0, 10, 3], dtype=float)

print("\n1. Проверка доминирования (как есть):")
ok_before = check_diag_dominance(A2, "исходная система")
print(f"Доминирование выполнено: {ok_before}")

# Эксперимент 1: как есть
print("\n2. Эксперимент 1 (как есть, x0=zeros, eps=1e-10, max_iter=500):")
x2, j2, st2 = jacobi(A2, b2, x0=np.zeros(4), eps=1e-10, max_iter=500)
print(f"Статус: {st2}, итераций: {len(j2)}, последняя невязка: {j2[-1]['residual']:.3e}")

plt.figure(figsize=(8, 5))
plt.semilogy([r["iter"] for r in j2], [r["residual"] for r in j2], 'o-', color='crimson')
plt.xlabel("Итерация")
plt.ylabel("Невязка (log)")
plt.title("Эксперимент 1: исходная система (не сходится)")
plt.grid(True, alpha=0.3)
plt.show()

# Эксперимент 2: перестановка строк 1<->2 и 3<->4
A2_perm = A2[[1, 0, 3, 2], :]
b2_perm = b2[[1, 0, 3, 2]]

print("\n3. Эксперимент 2 (после перестановки строк 1<->2, 3<->4):")
ok_after = check_diag_dominance(A2_perm, "переставленная система")
print(f"Доминирование выполнено: {ok_after}")

x2_p, j2_p, st2_p = jacobi(A2_perm, b2_perm, x0=np.zeros(4), eps=1e-10, max_iter=500)
print(f"Статус: {st2_p}, итераций: {len(j2_p)}")

plt.figure(figsize=(8, 5))
plt.semilogy([r["iter"] for r in j2_p], [r["residual"] for r in j2_p], 'o-', color='steelblue')
plt.xlabel("Итерация")
plt.ylabel("Невязка (log)")
plt.title("Эксперимент 2: переставленная система (сходится)")
plt.grid(True, alpha=0.3)
plt.show()

# Эксперимент 3: разные x0 на переставленной системе
print("\n4. Эксперимент 3 (разные x0 на переставленной системе):")
rng = np.random.default_rng(0)
x0_variants = [
    ("нули", np.zeros(4)),
    ("единицы", np.ones(4)),
    ("случайный", rng.normal(size=4)),
]
print(f"{'x0':>12} | {'статус':>10} | {'итераций':>10}")
print("-" * 38)
for name, x0 in x0_variants:
    _, j_v, st_v = jacobi(A2_perm, b2_perm, x0=x0, eps=1e-10, max_iter=500)
    print(f"{name:>12} | {st_v:>10} | {len(j_v):>10}")