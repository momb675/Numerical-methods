import math
import numpy as np

print("ЗАДАНИЕ: Введение в численные методы")

print("\n Кейс 1: Градиентный спуск (F(x) = (x-3)^2)")

def gradient_descent(start_x, learning_rate, steps=20):
    x = start_x
    for step in range(steps):
        gradient = 2 * (x - 3)
        x = x - learning_rate * gradient
        if step < 5 or step == steps - 1:  # выводим первые 5 и последний шаг
            print(f"шаг {step+1:2d}: x = {x:.6f}")
    return x

print("Стандартный шаг (0.1):")
x_final = gradient_descent(0.0, 0.1, steps=20)
print(f"Итог: x = {x_final:.6f} (должно быть близко к 3)")

print("\nЭксперимент: слишком маленький шаг (0.01), 100 итераций:")
x_slow = gradient_descent(0.0, 0.01, steps=100)
print(f"Итог: x = {x_slow:.6f} (всё ещё далеко от 3)")

print("\nЭксперимент: слишком большой шаг (0.5) - расходится:")
x_fast = gradient_descent(0.0, 0.5, steps=5)
print(f"Итог: x = {x_fast:.6f} (улетает в бесконечность)")

print("\nКейс 2: Метод наименьших квадратов")
speeds = np.array([10, 20, 30, 40, 50])
consumption = np.array([6.1, 8.9, 11.2, 13.8, 16.1])

coeffs = np.polyfit(speeds, consumption, 1)
print(f"Коэффициенты прямой (наклон, сдвиг): {coeffs}")
print(f"Уравнение: расход = {coeffs[0]:.3f} * скорость + {coeffs[1]:.3f}")

print("\nКейс 3: Прогноз нагрузки")
history = [120, 135, 128, 150, 145, 160]
forecast = sum(history[-3:]) / 3
print(f"Последние 3 дня: {history[-3:]}")
print(f"Прогноз на завтра (среднее за 3 дня): {forecast:.0f}")

print("\n-Кейс 4: Жадный алгоритм")
# Упрощенная модель: точки на прямой
points = [0, 10, 25, 40, 55]
start = 0
visited = [start]
current = start

while len(visited) < len(points):
    unvisited = [p for p in points if p not in visited]
    # Ищем ближайшую точку
    next_point = min(unvisited, key=lambda p: abs(p - current))
    visited.append(next_point)
    current = next_point

print(f"Маршрут (жадно): {visited}")