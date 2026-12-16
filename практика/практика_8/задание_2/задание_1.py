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


print("="*60)
print("ЗАДАЧА 1: Восстановить значение по таблице (e^x)")
print("="*60)

x_table = np.array([0, 1, 2, 3, 4], dtype=float)
y_table = np.array([1.0, 2.718, 7.389, 20.086, 54.598], dtype=float)

x_test = [0.5, 1.5, 2.5, 3.5]

print(f"\n{'x':>5} | {'e^x (эталон)':>14} | {'Линейная':>12} | {'Ошибка':>10} | {'Лагранж':>12} | {'Ошибка':>10}")
print("-" * 78)

for x in x_test:
    true_val = np.exp(x)
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    err_lin = abs(lin - true_val)
    err_lag = abs(lag - true_val)
    print(f"{x:>5.1f} | {true_val:>14.6f} | {lin:>12.6f} | {err_lin:>10.2e} | {lag:>12.6f} | {err_lag:>10.2e}")

# График для Задачи 1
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


print("\n" + "="*60)
print("ЗАДАЧА 2: Феномен Рунге (f(x) = 1/(1 + 25x^2))")
print("="*60)

def runge_func(x):
    return 1.0 / (1.0 + 25.0 * x**2)

x_dense_runge = np.linspace(-1, 1, 500)
y_true_runge = runge_func(x_dense_runge)

n_values = [4, 8, 12, 16]
fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes = axes.ravel()

print(f"\n{'n':>3} | {'Узлов':>6} | {'Макс. ошибка':>15}")
print("-" * 30)

for idx, n in enumerate(n_values):
    # Равномерная сетка из n+1 узлов
    x_nodes = np.linspace(-1, 1, n + 1)
    y_nodes = runge_func(x_nodes)
    
    # Значения полинома Лагранжа на плотной сетке
    y_lag = np.array([lagrange(x_nodes, y_nodes, x) for x in x_dense_runge])
    
    # Максимальная ошибка между узлами
    max_err = np.max(np.abs(y_lag - y_true_runge))
    print(f"{n:>3} | {n+1:>6} | {max_err:>15.6f}")
    
    # График
    ax = axes[idx]
    ax.plot(x_dense_runge, y_true_runge, 'k--', label='f(x) истина', lw=1.5)
    ax.plot(x_dense_runge, y_lag, 'r-', label=f'Лагранж (n={n})', lw=1.5)
    ax.plot(x_nodes, y_nodes, 'ko', markersize=6, label='узлы')
    ax.set_title(f"n = {n} (макс. ошибка: {max_err:.3f})")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)

plt.tight_layout()
plt.show()