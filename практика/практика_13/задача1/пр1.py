import numpy as np
import matplotlib.pyplot as plt

def least_squares_linear(x, y):
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b

print("ЗАДАЧА 1: Линейная аппроксимация с выбросом")

rng = np.random.default_rng(0)
n = 30
x = rng.uniform(0, 10, n)
y_true = 3.0 * x + 2.0
y = y_true + rng.normal(0, 1.5, n)
y[15] += 20.0  

a, b = least_squares_linear(x, y)
print(f"\nМНК (с выбросом): y = {a:.4f} x + {b:.4f}")

mask = np.ones(n, dtype=bool)
mask[15] = False
a_clean, b_clean = least_squares_linear(x[mask], y[mask])
print(f"МНК (без выброса): y = {a_clean:.4f} x + {b_clean:.4f}")
print(f"Истина:            y = 3.0000 x + 2.0000")

y_pred = a * x + b
residuals = y - y_pred
ss_res = np.sum(residuals ** 2)
ss_tot = np.sum((y - y.mean()) ** 2)
r2 = 1 - ss_res / ss_tot
rmse = np.sqrt(ss_res / n)

print(f"\nС выбросом: R² = {r2:.4f}, RMSE = {rmse:.4f}")
print(f"max |остаток| = {np.max(np.abs(residuals)):.4f}")

y_pred_clean = a_clean * x[mask] + b_clean
residuals_clean = y[mask] - y_pred_clean
ss_res_clean = np.sum(residuals_clean ** 2)
ss_tot_clean = np.sum((y[mask] - y[mask].mean()) ** 2)
r2_clean = 1 - ss_res_clean / ss_tot_clean
rmse_clean = np.sqrt(ss_res_clean / len(x[mask]))

print(f"Без выброса: R² = {r2_clean:.4f}, RMSE = {rmse_clean:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
axes[0].scatter(x, y, alpha=0.6, color='steelblue', label='наблюдения')
axes[0].plot(x, y_pred, 'r-', lw=2, label=f'МНК: y = {a:.3f}x + {b:.3f}')
axes[0].plot(x, y_true, 'g--', lw=1, alpha=0.7, label='истина: y = 3x + 2')
axes[0].set_xlabel('x')
axes[0].set_xlabel('y')
axes[0].set_title(f'Линейная аппроксимация (с выбросом), R² = {r2:.4f}')
axes[0].grid(True, alpha=0.3)
axes[0].legend()

axes[1].scatter(y_pred, residuals, alpha=0.6, color='crimson')
axes[1].axhline(0, color='black', lw=1, linestyle='--')
axes[1].scatter([y_pred[15]], [residuals[15]], color='blue', s=100, zorder=5, label='выброс')
axes[1].set_xlabel('прогноз ŷ')
axes[0].set_ylabel('остаток y - ŷ')
axes[0].set_title('Остатки линейной модели (видна парабола)')
axes[0].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()