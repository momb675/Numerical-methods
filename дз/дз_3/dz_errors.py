import math
import numpy as np

print("БЛОК 1. АБСОЛЮТНАЯ И ОТНОСИТЕЛЬНАЯ ПОГРЕШНОСТЬ")

#Задача 1 
def calc_errors(x, x_star):
    abs_err = abs(x - x_star)
    rel_err = abs_err / abs(x_star) * 100
    return abs_err, rel_err

print("\nЗадача 1:")
pairs = [
    (3.14, math.pi),
    (2.718, math.e),
    (9.8, 9.81),
    (0.333, 1/3)
]
for i, (x, x_star) in enumerate(pairs, 1):
    a, r = calc_errors(x, x_star)
    print(f"{i}. x={x}, x*={x_star:.5f} -> dx={a:.2e}, dx_rel={r:.2f}%")

# Задача 3 
def relative_error(error, max_val):
    if max_val == 0:
        return float('inf')
    return abs(error - max_val) / abs(max_val)

print("\nЗадача 3:")
print("relative_error(3.14, math.pi):", relative_error(3.14, math.pi))

# Задача 4
print("\nЗадача 4:")
x = 47.3
low = x / 1.001
high = x / 0.999
print(f"x* лежит в диапазоне: [{low:.4f}, {high:.4f}]")

# Задача 5
print("\nЗадача 5:")
print("Датчик В точнее при температуре T < 60 градусов.")

print("БЛОК 2. ЗНАЧАЩИЕ ЦИФРЫ И ОКРУГЛЕНИЕ")

#Задача 8 
print("\nЗадача 8 (Banker's rounding):")
vals = [0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5]
for v in vals:
    print(f"round({v}) = {round(v)}")

#Задача 9
print("\nЗадача 9 (Промежуточное округление):")
print("Здесь в задании опечатка в формуле, пропущена функция для суммирования.")

print("БЛОК 3. НАКОПЛЕНИЕ ОШИБОК")

#Задача 10 
print("\nЗадача 10 (0.1 + 0.2):")
a, b = 0.1, 0.2
c = a + b
print(f"0.1 + 0.2 = {c}")
print(f"c == 0.3: {c == 0.3}")
print(f"c - 0.3 = {c - 0.3}")
print(f"math.isclose(c, 0.3): {math.isclose(c, 0.3)}")

#Задача 11
print("\nЗадача 11 (Катастрофическая потеря точности):")
a = 1 + 1e-15
b = 1
print(f"a - b = {a - b} (ожидалось 1e-15)")

b_coef = 1e6
c_coef = 1
D = b_coef**2 - 4*1*c_coef
x1 = (-b_coef + math.sqrt(D)) / 2
x2 = (-b_coef - math.sqrt(D)) / 2
x1_better = c_coef / (1 * x2)
print(f"Меньший корень (плохо): {x1}")
print(f"Меньший корень (хорошо): {x1_better}")

#Задача 12
print("\nЗадача 12 (Накопление в цикле):")
n = 1_000_000
x_list = [0.1] * n
total = 0.0
for x in x_list:
    total += x
exact = 0.1 * n
print(f"Цикл: {total}")
print(f"Точное (умножение): {exact}")
print(f"math.fsum: {math.fsum(x_list)}")