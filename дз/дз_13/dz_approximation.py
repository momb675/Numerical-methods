import numpy as np
import matplotlib.pyplot as plt

def least_squares_linear(x, y):
    """Возвращает (a, b) для модели y = a*x + b."""
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b

def calc_metrics(y_true, y_pred):
    residuals = y_true - y_pred
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y_true - y_true.mean()) ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / len(y_true))
    return r2, rmse, residuals


print("ЗАДАЧА 1. Взвешенный МНК")

rng = np.random.default_rng(3)
n1, n2 = 10, 15
x1 = rng.uniform(0, 10, n1)
x2 = rng.uniform(0, 10, n2)
x = np.concatenate([x1, x2])

y1 = 4 * x1 - 1 + rng.normal(0, 0.5, n1)
y2 = 4 * x2 - 1 + rng.normal(0, 3.0, n2)
y = np.concatenate([y1, y2])

# Веса: w_i = 1 / sigma_i^2
w = np.concatenate([np.full(n1, 1 / 0.5**2), np.full(n2, 1 / 3.0**2)])

# Обычный МНК
a_ols, b_ols = least_squares_linear(x, y)
y_pred_ols = a_ols * x + b_ols
r2_ols, rmse_ols, res_ols = calc_metrics(y, y_pred_ols)

# Взвешенный МНК
def weighted_ls(x, y, w):
    W = np.sum(w)
    Wx = np.sum(w * x)
    Wy = np.sum(w * y)
    Wxy = np.sum(w * x * y)
    Wxx = np.sum(w * x * x)
    a = (W * Wxy - Wx * Wy) / (W * Wxx - Wx ** 2)
    b = (Wy - a * Wx) / W
    return a, b

a_wls, b_wls = weighted_ls(x, y, w)
y_pred_wls = a_wls * x + b_wls
r2_wls, rmse_wls, res_wls = calc_metrics(y, y_pred_wls)

print(f"\n{'Метод':<18} | {'a':>8} | {'b':>8} | {'R^2':>8} | {'RMSE':>8}")
print("-" * 60)
print(f"{'Обычный МНК':<18} | {a_ols:>8.4f} | {b_ols:>8.4f} | {r2_ols:>8.4f} | {rmse_ols:>8.4f}")
print(f"{'Взвешенный МНК':<18} | {a_wls:>8.4f} | {b_wls:>8.4f} | {r2_wls:>8.4f} | {rmse_wls:>8.4f}")
print(f"{'Истина':<18} | {4.0:>8.4f} | {-1.0:>8.4f} | {'—':>8} | {'—':>8}")

# График 1: точки и прямые
plt.figure(figsize=(9, 5))
plt.scatter(x1, y1, color='steelblue', marker='o', label='Группа 1 (σ=0.5)')
plt.scatter(x2, y2, color='orange', marker='s', label='Группа 2 (σ=3.0)')
xx = np.linspace(0, 10, 100)
plt.plot(xx, 4 * xx - 1, 'k--', label='Истина: y = 4x - 1', lw=1.5)
plt.plot(xx, a_ols * xx + b_ols, 'r-', label=f'МНК: y = {a_ols:.2f}x + {b_ols:.2f}', lw=2)
plt.plot(xx, a_wls * xx + b_wls, 'g-', label=f'Взвеш. МНК: y = {a_wls:.2f}x + {b_wls:.2f}', lw=2)
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 1: Обычный vs взвешенный МНК")
plt.xlabel("x")
plt.ylabel("y")
plt.show()

# График 2: остатки
plt.figure(figsize=(9, 5))
plt.scatter(y_pred_ols, res_ols, color='crimson', marker='o', alpha=0.7, label='Обычный МНК')
plt.scatter(y_pred_wls, res_wls, color='green', marker='x', alpha=0.7, label='Взвешенный МНК')
plt.axhline(0, color='black', linestyle='--')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Остатки обычного и взвешенного МНК")
plt.xlabel("Прогноз")
plt.ylabel("Остаток")
plt.show()


print("ЗАДАЧА 2. Полиномиальная аппроксимация (степени 1–5)")

rng2 = np.random.default_rng(4)
n_poly = 50
x_poly = rng2.uniform(-3, 3, n_poly)
y_true_poly = x_poly**3 - 2 * x_poly**2 + x_poly + 5
y_poly = y_true_poly + rng2.normal(0, 2.0, n_poly)

print(f"\n{'Степень':>8} | {'R^2':>8} | {'RMSE':>8} | {'Коэффициенты'}")
print("-" * 68)
for deg in [1, 2, 3, 4, 5]:
    coeffs = np.polyfit(x_poly, y_poly, deg)
    y_pred = np.polyval(coeffs, x_poly)
    r2, rmse, _ = calc_metrics(y_poly, y_pred)
    print(f"{deg:>8} | {r2:>8.4f} | {rmse:>8.4f} | {np.round(coeffs, 4)}")

print(f"Истина (deg=3): коэффициенты [1, -2, 1, 5]")

# График полиномов
xx_poly = np.linspace(-3, 3, 300)
plt.figure(figsize=(10, 6))
plt.scatter(x_poly, y_poly, color='gray', alpha=0.5, label='Данные')
plt.plot(xx_poly, xx_poly**3 - 2 * xx_poly**2 + xx_poly + 5, 'k--', lw=2, label='Истина (куб)')
colors = ['blue', 'cyan', 'green', 'orange', 'red']
for deg, col in zip([1, 2, 3, 4, 5], colors):
    coeffs = np.polyfit(x_poly, y_poly, deg)
    plt.plot(xx_poly, np.polyval(coeffs, xx_poly), color=col, lw=1.5, label=f'deg={deg}')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 2: Полиномы разных степеней")
plt.xlabel("x")
plt.ylabel("y")
plt.show()

# Графики остатков для степеней 1, 3, 5
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for ax, deg in zip(axes, [1, 3, 5]):
    coeffs = np.polyfit(x_poly, y_poly, deg)
    res = y_poly - np.polyval(coeffs, x_poly)
    ax.scatter(x_poly, res, color='crimson', alpha=0.7)
    ax.axhline(0, color='black', linestyle='--')
    ax.set_title(f"Остатки deg={deg}")
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


print("ЗАДАЧА 3. Многомерная линейная регрессия")

rng3 = np.random.default_rng(5)
n_reg = 100
x1_r = rng3.uniform(0, 5, n_reg)
x2_r = rng3.uniform(0, 5, n_reg)
y_r = 2 * x1_r + 3 * x2_r + 4 + rng3.normal(0, 1.0, n_reg)

# Матрица X (100, 3): единицы, x1, x2
X = np.column_stack([np.ones(n_reg), x1_r, x2_r])
beta = np.linalg.lstsq(X, y_r, rcond=None)[0]
print("Коэффициенты (МНК/lstsq):", np.round(beta, 4))

# Проверка через нормальные уравнения (solve)
beta_solve = np.linalg.solve(X.T @ X, X.T @ y_r)
print("Коэффициенты (solve):    ", np.round(beta_solve, 4))

print(f"\n{'Коэффициент':<12} | {'МНК':>8} | {'NumPy':>8} | {'Истина':>8} | {'Ошибка':>8}")
print("-" * 56)
for name, b_m, b_n, b_t in zip(["β0", "β1", "β2"], beta, beta_solve, [4.0, 2.0, 3.0]):
    print(f"{name:<12} | {b_m:>8.4f} | {b_n:>8.4f} | {b_t:>8.2f} | {abs(b_m - b_t):>8.4f}")

y_pred_r = X @ beta
r2_r, rmse_r, res_r = calc_metrics(y_r, y_pred_r)
print(f"\nR^2 = {r2_r:.4f}, RMSE = {rmse_r:.4f}")

# График: прогноз vs наблюдение
plt.figure(figsize=(7, 7))
plt.scatter(y_pred_r, y_r, color='steelblue', alpha=0.7)
plt.plot([0, 30], [0, 30], 'r--', lw=2, label='Идеальное совпадение y = ŷ')
plt.xlabel("Прогноз ŷ")
plt.ylabel("Наблюдение y")
plt.title("Задача 3: Прогноз vs Наблюдение")
plt.grid(True, alpha=0.3)
plt.legend()
plt.show()

# График остатков
plt.figure(figsize=(8, 5))
plt.scatter(y_pred_r, res_r, color='crimson', alpha=0.7)
plt.axhline(0, color='black', linestyle='--')
plt.xlabel("Прогноз ŷ")
plt.ylabel("Остаток y - ŷ")
plt.title("Задача 3: Остатки многомерной регрессии")
plt.grid(True, alpha=0.3)
plt.show()