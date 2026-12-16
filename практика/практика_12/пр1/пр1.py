import numpy as np
import matplotlib.pyplot as plt

def linear_interp(x_nodes, y_nodes, x):
    """Кусочно-линейная интерполяция."""
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона [{x_nodes[0]}, {x_nodes[-1]}]")

def lagrange(x_nodes, y_nodes, x):
    """Интерполяционный полином Лагранжа."""
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result

print("ЗАДАЧА 1: Восстановить значение по таблице (e^x)")
x_table = np.array([0, 1, 2, 3, 4], dtype=float)
y_table = np.array([1.0, 2.718, 7.389, 20.086, 54.598], dtype=float)

x_test = [0.5, 1.5, 2.5, 3.5]

print(f"\n{'x':>5} | {'e^x (эталон)':>14} | {'Линейная':>12} | {'Ошибка':>10} | {'Лагранж':>12} | {'Ошибка':>10}")

for x in x_test:
    true_val = np.exp(x)
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    err_lin = abs(lin - true_val)
    err_lag = abs(lag - true_val)
    print(f"{x:>5.1f} | {true_val:>14.6f} | {lin:>12.6f} | {err_lin:>10.2e} | {lag:>12.6f} | {err_lag:>10.2e}")

x_dense = np.linspace(x_table[0], x_table[-1], 300)
y_true = np.exp(x_dense)
y_lin = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
y_lag = np.array([lagrange(x_table, y_table, x) for x in x_dense])

plt.figure(figsize=(9, 5))
plt.plot(x_dense, y_true, 'k--', label='Истинная e^x', lw=1.5)
plt.plot(x_dense, y_lin, 'b-', label='Линейная интерполяция', lw=2)
plt.plot(x_dense, y_lag, 'r-', label='Полином Лагранжа', lw=1.5)
plt.plot(x_table, y_table, 'ko', markersize=8, label='Узлы таблицы')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 1: Интерполяция e^x")
plt.xlabel("x")
plt.ylabel("y")
plt.show()

# import numpy as np
# import matplotlib.pyplot as plt

# # ============================================================
# # ФУНКЦИЯ ИЗ ЛЕКЦИИ: МНК для y = a*x + b
# # ============================================================
# def least_squares_linear(x, y):
#     """
#     Возвращает (a, b) для модели y = a*x + b по формулам нормальных уравнений.
#     """
#     n = len(x)
#     sum_x = np.sum(x)
#     sum_y = np.sum(y)
#     sum_xx = np.sum(x * x)
#     sum_xy = np.sum(x * y)
#     a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
#     b = (sum_y - a * sum_x) / n
#     return a, b


# # ============================================================
# # ЗАДАЧА 1. Линейная аппроксимация с выбросом
# # ============================================================
# print("="*60)
# print("ЗАДАЧА 1: Линейная аппроксимация с выбросом")
# print("="*60)

# # 1. Синтетические шумные данные (как в лекции, но с выбросом)
# rng = np.random.default_rng(0)
# n = 30
# x = rng.uniform(0, 10, n)
# y_true = 3.0 * x + 2.0
# y = y_true + rng.normal(0, 1.5, n)
# y[15] += 20.0  # подбрасываем выброс в 15-ю точку (i=15)

# # 2. МНК по всем 30 точкам (с выбросом)
# a, b = least_squares_linear(x, y)
# print(f"\nМНК (с выбросом): y = {a:.4f} x + {b:.4f}")

# # 3. МНК без выброса (исключаем 15-ю точку)
# mask = np.ones(n, dtype=bool)
# mask[15] = False
# a_clean, b_clean = least_squares_linear(x[mask], y[mask])
# print(f"МНК (без выброса): y = {a_clean:.4f} x + {b_clean:.4f}")
# print(f"Истина:            y = 3.0000 x + 2.0000")

# # 4. Прогноз, остатки, метрики (как в лекции)
# y_pred = a * x + b
# residuals = y - y_pred
# ss_res = np.sum(residuals ** 2)
# ss_tot = np.sum((y - y.mean()) ** 2)
# r2 = 1 - ss_res / ss_tot
# rmse = np.sqrt(ss_res / n)

# print(f"\nС выбросом: R² = {r2:.4f}, RMSE = {rmse:.4f}")
# print(f"max |остаток| = {np.max(np.abs(residuals)):.4f}")

# # Метрики без выброса
# y_pred_clean = a_clean * x[mask] + b_clean
# residuals_clean = y[mask] - y_pred_clean
# ss_res_clean = np.sum(residuals_clean ** 2)
# ss_tot_clean = np.sum((y[mask] - y[mask].mean()) ** 2)
# r2_clean = 1 - ss_res_clean / ss_tot_clean
# rmse_clean = np.sqrt(ss_res_clean / len(x[mask]))

# print(f"Без выброса: R² = {r2_clean:.4f}, RMSE = {rmse_clean:.4f}")

# # 5. Графики (как в лекции: слева точки+прямая, справа остатки)
# fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# axes[0].scatter(x, y, alpha=0.6, color='steelblue', label='наблюдения')
# axes[0].plot(x, y_pred, 'r-', lw=2, label=f'МНК: y = {a:.3f}x + {b:.3f}')
# axes[0].plot(x, y_true, 'g--', lw=1, alpha=0.7, label='истина: y = 3x + 2')
# axes[0].set_xlabel('x')
# axes[0].set_ylabel('y')
# axes[0].set_title(f'Линейная аппроксимация (с выбросом), R² = {r2:.4f}')
# axes[0].grid(True, alpha=0.3)
# axes[0].legend()

# axes[1].scatter(y_pred, residuals, alpha=0.6, color='crimson')
# axes[1].axhline(0, color='black', lw=1, linestyle='--')
# axes[1].scatter([y_pred[15]], [residuals[15]], color='blue', s=100, zorder=5, label='выброс')
# axes[1].set_xlabel('прогноз ŷ')
# axes[1].set_ylabel('остаток y - ŷ')
# axes[1].set_title('График остатков (с выбросом)')
# axes[1].grid(True, alpha=0.3)
# axes[1].legend()

# plt.tight_layout()
# plt.show()


# # ============================================================
# # ЗАДАЧА 2. Выбор модели: линейная или квадратичная
# # ============================================================
# print("\n" + "="*60)
# print("ЗАДАЧА 2: Выбор модели (линейная, квадратичная, кубическая)")
# print("="*60)

# # 1. Генерируем данные с rng = default_rng(1)
# rng2 = np.random.default_rng(1)
# n2 = 40
# x2 = rng2.uniform(-5, 5, n2)
# y2 = 0.5 * x2**2 + x2 + 3.0 + rng2.normal(0, 1.0, n2)

# # 2. Линейная модель (deg=1)
# coef_lin = np.polyfit(x2, y2, deg=1)
# y_pred_lin = np.polyval(coef_lin, x2)
# ss_res_lin = np.sum((y2 - y_pred_lin)**2)
# ss_tot_lin = np.sum((y2 - y2.mean())**2)
# r2_lin = 1 - ss_res_lin / ss_tot_lin
# rmse_lin = np.sqrt(ss_res_lin / n2)

# # 3. Квадратичная модель (deg=2)
# coef_quad = np.polyfit(x2, y2, deg=2)
# y_pred_quad = np.polyval(coef_quad, x2)
# ss_res_quad = np.sum((y2 - y_pred_quad)**2)
# r2_quad = 1 - ss_res_quad / ss_tot_lin
# rmse_quad = np.sqrt(ss_res_quad / n2)

# # 4. Кубическая модель (deg=3)
# coef_cub = np.polyfit(x2, y2, deg=3)
# y_pred_cub = np.polyval(coef_cub, x2)
# ss_res_cub = np.sum((y2 - y_pred_cub)**2)
# r2_cub = 1 - ss_res_cub / ss_tot_lin
# rmse_cub = np.sqrt(ss_res_cub / n2)

# # 5. Таблица
# print(f"\n{'Модель':<14} | {'R^2':>8} | {'RMSE':>8} | {'Коэффициенты'}")
# print("-" * 65)
# print(f"{'Линейная':<14} | {r2_lin:>8.4f} | {rmse_lin:>8.4f} | {np.round(coef_lin, 4)}")
# print(f"{'Квадратичная':<14} | {r2_quad:>8.4f} | {rmse_quad:>8.4f} | {np.round(coef_quad, 4)}")
# print(f"{'Кубическая':<14} | {r2_cub:>8.4f} | {rmse_cub:>8.4f} | {np.round(coef_cub, 4)}")
# print(f"{'Истина':<14} | {'—':>8} | {1.0:>8.4f} | [0.5, 1.0, 3.0] (deg=2)")

# # 6. Графики остатков для линейной и квадратичной моделей
# residuals_lin = y2 - y_pred_lin
# residuals_quad = y2 - y_pred_quad

# fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# axes[0].scatter(y_pred_lin, residuals_lin, alpha=0.6, color='crimson')
# axes[0].axhline(0, color='black', lw=1, linestyle='--')
# axes[0].set_xlabel('прогноз ŷ')
# axes[0].set_ylabel('остаток y - ŷ')
# axes[0].set_title('Остатки линейной модели (видна парабола)')
# axes[0].grid(True, alpha=0.3)

# axes[1].scatter(y_pred_quad, residuals_quad, alpha=0.6, color='steelblue')
# axes[1].axhline(0, color='black', lw=1, linestyle='--')
# axes[1].set_xlabel('прогноз ŷ')
# axes[1].set_ylabel('остаток y - ŷ')
# axes[1].set_title('Остатки квадратичной модели (структуры нет)')
# axes[1].grid(True, alpha=0.3)

# plt.tight_layout()
# plt.show()