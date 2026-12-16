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


print("ЗАДАЧА 1. Таблица значений e^x")

x_table1 = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
y_table1 = np.array([1.000, 1.649, 2.718, 4.482, 7.389, 12.182, 20.086])

x_test1 = [0.25, 0.75, 1.25, 1.75, 2.25, 2.75]

print(f"\n{'x':>5} | {'e^x (эталон)':>14} | {'Линейная':>12} | {'Ошибка лин.':>10} | {'Лагранж':>12} | {'Ошибка Лагр.':>10}")
print("-" * 82)

for x in x_test1:
    true_val = np.exp(x)
    lin = linear_interp(x_table1, y_table1, x)
    lag = lagrange(x_table1, y_table1, x)
    err_lin = abs(lin - true_val)
    err_lag = abs(lag - true_val)
    print(f"{x:>5.2f} | {true_val:>14.6f} | {lin:>12.6f} | {err_lin:>10.2e} | {lag:>12.6f} | {err_lag:>10.2e}")

# График для Задачи 1
x_dense1 = np.linspace(x_table1[0], x_table1[-1], 300)
y_true1 = np.exp(x_dense1)
y_lin1 = np.array([linear_interp(x_table1, y_table1, x) for x in x_dense1])
y_lag1 = np.array([lagrange(x_table1, y_table1, x) for x in x_dense1])

plt.figure(figsize=(9, 5))
plt.plot(x_dense1, y_true1, 'k--', label='Истинная e^x', lw=1.5)
plt.plot(x_dense1, y_lin1, 'b-', label='Линейная', lw=2)
plt.plot(x_dense1, y_lag1, 'r-', label='Лагранж', lw=1.5)
plt.plot(x_table1, y_table1, 'ko', markersize=8, label='Узлы таблицы')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 1: Интерполяция e^x")
plt.xlabel("x")
plt.ylabel("y")
plt.show()


print("ЗАДАЧА 2. Функция |x| на [-2, 2]")

x_table2 = np.linspace(-2, 2, 9)   # 9 равномерных узлов
y_table2 = np.abs(x_table2)

x_test2 = [-1.75, -0.75, -0.25, 0.25, 0.75, 1.75]

print(f"\n{'x':>6} | {'|x| (эталон)':>12} | {'Линейная':>12} | {'Ошибка лин.':>10} | {'Лагранж':>12} | {'Ошибка Лагр.':>12}")
print("-" * 86)

for x in x_test2:
    true_val = abs(x)
    lin = linear_interp(x_table2, y_table2, x)
    lag = lagrange(x_table2, y_table2, x)
    err_lin = abs(lin - true_val)
    err_lag = abs(lag - true_val)
    print(f"{x:>6.2f} | {true_val:>12.6f} | {lin:>12.6f} | {err_lin:>10.2e} | {lag:>12.6f} | {err_lag:>12.2e}")

# График для Задачи 2
x_dense2 = np.linspace(-2, 2, 500)
y_true2 = np.abs(x_dense2)
y_lin2 = np.array([linear_interp(x_table2, y_table2, x) for x in x_dense2])
y_lag2 = np.array([lagrange(x_table2, y_table2, x) for x in x_dense2])

plt.figure(figsize=(9, 5))
plt.plot(x_dense2, y_true2, 'k--', label='|x|', lw=1.5)
plt.plot(x_dense2, y_lin2, 'b-', label='Линейная', lw=2)
plt.plot(x_dense2, y_lag2, 'r-', label='Лагранж', lw=1.5)
plt.plot(x_table2, y_table2, 'ko', markersize=8, label='Узлы')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 2: Интерполяция |x| (излом)")
plt.xlabel("x")
plt.ylabel("y")
plt.show()


print("ЗАДАЧА 3. Температура за сутки (пропуск в 12:00)")

hours_all = np.array([0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22])
temp_all = np.array([15.2, 14.1, 13.5, 14.8, 17.2, 20.5, 23.1, 24.0, 23.2, 20.1, 17.5, 15.8])

# Удаляем точку x = 12 (индекс 6)
mask = hours_all != 12
hours_train = hours_all[mask]
temp_train = temp_all[mask]

true_12 = 23.1

lin_12 = linear_interp(hours_train, temp_train, 12)
lag_12 = lagrange(hours_train, temp_train, 12)

err_lin_12 = abs(lin_12 - true_12)
err_lag_12 = abs(lag_12 - true_12)
rel_lin_12 = err_lin_12 / true_12 * 100
rel_lag_12 = err_lag_12 / true_12 * 100

print(f"\n{'Метод':<12} | {'Значение x=12':>14} | {'Ошибка абс.':>12} | {'Ошибка отн. (%)':>15}")
print("-" * 62)
print(f"{'Линейная':<12} | {lin_12:>14.4f} | {err_lin_12:>12.4f} | {rel_lin_12:>15.4f}")
print(f"{'Лагранж':<12} | {lag_12:>14.4f} | {err_lag_12:>12.4f} | {rel_lag_12:>15.4f}")
print(f"{'Настоящее':<12} | {true_12:>14.4f} | {'—':>12} | {'—':>15}")

# Восстановление дополнительных точек x = 3, 7, 13, 19
print("\nВосстановление других пропущенных точек (без эталона):")
print(f"{'x':>5} | {'Линейная':>12} | {'Лагранж':>12}")
print("-" * 36)
for x in [3, 7, 13, 19]:
    l_v = linear_interp(hours_train, temp_train, x)
    g_v = lagrange(hours_train, temp_train, x)
    print(f"{x:>5} | {l_v:>12.4f} | {g_v:>12.4f}")

# График для Задачи 3
x_dense3 = np.linspace(0, 22, 300)
y_lin3 = np.array([linear_interp(hours_train, temp_train, x) for x in x_dense3])
y_lag3 = np.array([lagrange(hours_train, temp_train, x) for x in x_dense3])

plt.figure(figsize=(10, 6))
plt.plot(hours_train, temp_train, 'ko', markersize=7, label='Известные узлы')
plt.plot(12, true_12, 'g*', markersize=14, label='Настоящая точка (12, 23.1)')
plt.plot(12, lin_12, 'b^', markersize=10, label=f'Линейная: {lin_12:.2f}')
plt.plot(12, lag_12, 'rD', markersize=8, label=f'Лагранж: {lag_12:.2f}')
plt.plot(x_dense3, y_lin3, 'b-', alpha=0.5, label='Линейная (кривая)')
plt.plot(x_dense3, y_lag3, 'r-', alpha=0.5, label='Лагранж (кривая)')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Задача 3: Восстановление температуры в 12:00")
plt.xlabel("Час")
plt.ylabel("Температура, °C")
plt.show()