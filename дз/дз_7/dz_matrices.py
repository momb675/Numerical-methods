import numpy as np
import matplotlib.pyplot as plt

# ЗАДАЧА 1. Поворот и отражение шестиугольника
print("ЗАДАЧА 1: Шестиугольник")

# Генерируем вершины шестиугольника
k = np.arange(6)
x = np.cos(2 * np.pi * k / 6)
y = np.sin(2 * np.pi * k / 6)
hexagon = np.column_stack((x, y))
# Замыкаем контур
hexagon = np.vstack([hexagon, hexagon[0]])

# 1. Матрица поворота на 45 градусов
theta = np.deg2rad(45)
rotate_45 = np.array([
    [np.cos(theta), -np.sin(theta)],
    [np.sin(theta),  np.cos(theta)]
])
hex_rotated = hexagon @ rotate_45.T

# 2. Матрица отражения относительно y = x
reflect_yx = np.array([
    [0, 1],
    [1, 0]
])
hex_reflected = hexagon @ reflect_yx.T

# 3. Визуализация
plt.figure(figsize=(8, 8))
plt.plot(hexagon[:, 0], hexagon[:, 1], 'o-', color='gray', label='Исходный', lw=2)
plt.plot(hex_rotated[:, 0], hex_rotated[:, 1], 'o-', color='crimson', label='Поворот 45°', lw=2)
plt.plot(hex_reflected[:, 0], hex_reflected[:, 1], 'o-', color='steelblue', label='Отражение (y=x)', lw=2)
plt.axhline(0, color='black', lw=0.5)
plt.axvline(0, color='black', lw=0.5)
plt.gca().set_aspect('equal')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Шестиугольник: исходный, повернутый и отраженный")
plt.savefig("graph_task1.png", dpi=150)
plt.show()

# ЗАДАЧА 2. Композиция и обратное преобразование
print("\n")
print("ЗАДАЧА 2: Композиция и обратное преобразование")

rng = np.random.default_rng(42)
points = rng.uniform(-2, 2, size=(200, 2))

# 1. Масштабирование
scale = np.array([
    [1.5, 0.0],
    [0.0, 0.5]
])
p_scaled = points @ scale.T

# 2. Поворот на 60 градусов
theta_60 = np.deg2rad(60)
rotate_60 = np.array([
    [np.cos(theta_60), -np.sin(theta_60)],
    [np.sin(theta_60),  np.cos(theta_60)]
])
p_rotated = p_scaled @ rotate_60.T

# 3. Перенос через однородные координаты
# Дополняем точки единицей
p_homo = np.hstack([p_rotated, np.ones((len(p_rotated), 1))])
# Матрица переноса 3x3
translate = np.array([
    [1, 0, 1],  # tx = 1
    [0, 1, -1], # ty = -1
    [0, 0, 1]
])
p_transformed = (translate @ p_homo.T).T
p_transformed = p_transformed[:, :2] # отбрасываем третью координату

# --- Восстановление исходных точек ---
# 1. Обратный перенос (-1, 1)
translate_inv = np.array([
    [1, 0, -1],
    [0, 1, 1],
    [0, 0, 1]
])
p_homo_inv = np.hstack([p_transformed, np.ones((len(p_transformed), 1))])
p_restored = (translate_inv @ p_homo_inv.T).T
p_restored = p_restored[:, :2]

# 2. Обратный поворот на -60
rotate_minus_60 = np.array([
    [np.cos(-theta_60), -np.sin(-theta_60)],
    [np.sin(-theta_60),  np.cos(-theta_60)]
])
p_restored = p_restored @ rotate_minus_60.T

# 3. Обратный масштаб
scale_inv = np.array([
    [1/1.5, 0.0],
    [0.0, 1/0.5]
])
p_restored = p_restored @ scale_inv.T

# Проверка
is_restored = np.allclose(points, p_restored, atol=1e-12)
print(f"Точки восстановлены верно: {is_restored}")

# Визуализация
plt.figure(figsize=(8, 8))
plt.scatter(points[:, 0], points[:, 1], color='gray', alpha=0.5, label='Исходные')
plt.scatter(p_transformed[:, 0], p_transformed[:, 1], color='crimson', alpha=0.5, label='Преобразованные')
plt.scatter(p_restored[:, 0], p_restored[:, 1], color='steelblue', alpha=0.5, s=10, label='Восстановленные')
plt.axhline(0, color='black', lw=0.5)
plt.axvline(0, color='black', lw=0.5)
plt.gca().set_aspect('equal')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title("Исходные, преобразованные и восстановленные точки")
plt.savefig("graph_task2.png", dpi=150)
plt.show()