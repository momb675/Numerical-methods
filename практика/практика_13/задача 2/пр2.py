import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# ФУНКЦИЯ ИЗ ЛЕКЦИИ: МНК для y = a*x + b
# ============================================================
def least_squares_linear(x, y):
    """
    Возвращает (a, b) для модели y = a*x + b по формулам нормальных уравнений.
    """
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b

print("ЗАДАЧА 2: Выбор модели (линейная, квадратичная, кубическая)")

# 1. Генерируем данные с rng = default_rng(1)
rng2 = np.random.default_rng(1)
n2 = 40
x2 = rng2.uniform(-5, 5, n2)
y2 = 0.5 * x2**2 + x2 + 3.0 + rng2.normal(0, 1.0, n2)

# 2. Линейная модель (deg=1)
coef_lin = np.polyfit(x2, y2, deg=1)
y_pred_lin = np.polyval(coef_lin, x2)
ss_res_lin = np.sum((y2 - y_pred_lin)**2)
ss_tot_lin = np.sum((y2 - y2.mean())**2)
r2_lin = 1 - ss_res_lin / ss_tot_lin
rmse_lin = np.sqrt(ss_res_lin / n2)

# 3. Квадратичная модель (deg=2)
coef_quad = np.polyfit(x2, y2, deg=2)
y_pred_quad = np.polyval(coef_quad, x2)
ss_res_quad = np.sum((y2 - y_pred_quad)**2)
r2_quad = 1 - ss_res_quad / ss_tot_lin
rmse_quad = np.sqrt(ss_res_quad / n2)

# 4. Кубическая модель (deg=3)
coef_cub = np.polyfit(x2, y2, deg=3)
y_pred_cub = np.polyval(coef_cub, x2)
ss_res_cub = np.sum((y2 - y_pred_cub)**2)
r2_cub = 1 - ss_res_cub / ss_tot_lin
rmse_cub = np.sqrt(ss_res_cub / n2)

# 5. Таблица
print(f"\n{'Модель':<14} | {'R^2':>8} | {'RMSE':>8} | {'Коэффициенты'}")
print("-" * 65)
print(f"{'Линейная':<14} | {r2_lin:>8.4f} | {rmse_lin:>8.4f} | {np.round(coef_lin, 4)}")
print(f"{'Квадратичная':<14} | {r2_quad:>8.4f} | {rmse_quad:>8.4f} | {np.round(coef_quad, 4)}")
print(f"{'Кубическая':<14} | {r2_cub:>8.4f} | {rmse_cub:>8.4f} | {np.round(coef_cub, 4)}")
print(f"{'Истина':<14} | {'—':>8} | {1.0:>8.4f} | [0.5, 1.0, 3.0] (deg=2)")

# 6. Графики остатков для линейной и квадратичной моделей
residuals_lin = y2 - y_pred_lin
residuals_quad = y2 - y_pred_quad

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].scatter(y_pred_lin, residuals_lin, alpha=0.6, color='crimson')
axes[0].axhline(0, color='black', lw=1, linestyle='--')
axes[0].set_xlabel('прогноз ŷ')
axes[0].set_ylabel('остаток y - ŷ')
axes[0].set_title('Остатки линейной модели (видна парабола)')
axes[0].grid(True, alpha=0.3)

axes[1].scatter(y_pred_quad, residuals_quad, alpha=0.6, color='steelblue')
axes[1].axhline(0, color='black', lw=1, linestyle='--')
axes[1].set_xlabel('прогноз ŷ')
axes[1].set_ylabel('остаток y - ŷ')
axes[1].set_title('Остатки квадратичной модели (структуры нет)')
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()