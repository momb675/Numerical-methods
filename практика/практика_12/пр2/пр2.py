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

print("ЗАДАЧА 2: Феномен Рунге (f(x) = 1/(1 + 25x^2))")

def runge_func(x):
    return 1.0 / (1.0 + 25.0 * x**2)

x_dense_runge = np.linspace(-1, 1, 500)
y_true_runge = runge_func(x_dense_runge)

n_values = [4, 8, 12, 16]

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes_flat = axes.flatten() 

print(f"\n{'n':>3} | {'Узлов':>6} | {'Макс. ошибка':>15}")
print("-" * 30)

for idx, n in enumerate(n_values):
    x_nodes = np.linspace(-1, 1, n + 1)
    y_nodes = runge_func(x_nodes)
    
    y_lag = np.array([lagrange(x_nodes, y_nodes, x) for x in x_dense_runge])
    
    max_err = np.max(np.abs(y_lag - y_true_runge))
    print(f"{n:>3} | {n+1:>6} | {max_err:>15.6f}")
    
    ax = axes_flat[idx]
    ax.plot(x_dense_runge, y_true_runge, 'k--', label='f(x) истина', lw=1.5)
    ax.plot(x_dense_runge, y_lag, 'r-', label=f'Лагранж (n={n})', lw=1.5)
    ax.plot(x_nodes, y_nodes, 'ko', markersize=6, label='узлы')
    ax.set_title(f"n = {n} (макс. ошибка: {max_err:.3f})")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)

plt.tight_layout()
plt.show()