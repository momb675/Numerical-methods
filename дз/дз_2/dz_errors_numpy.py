import math
from decimal import Decimal, getcontext

print("ЗАДАНИЕ: Погрешности и накопление ошибок")

print("\n 1. Абсолютная и относительная погрешность")
pi_approx = 3.14
pi_exact = math.pi
delta_pi = abs(pi_approx - pi_exact)
delta_rel_pi = delta_pi / pi_exact * 100

print(f"pi (прибл) = {pi_approx}")
print(f"pi (точн)  = {pi_exact:.6f}")
print(f"Абсолютная погрешность: {delta_pi:.6f}")
print(f"Относительная погрешность: {delta_rel_pi:.4f}%")

print("\n2. Округление (banker's rounding)")
print(f"round(0.5) = {round(0.5)}")
print(f"round(1.5) = {round(1.5)}")
print(f"round(2.5) = {round(2.5)}")
print(f"round(3.5) = {round(3.5)}")

print("\n 3. Классика 0.1 + 0.2")
res = 0.1 + 0.2
print(f"0.1 + 0.2 = {res}")
print(f"0.1 + 0.2 == 0.3: {res == 0.3}")
print(f"math.isclose(0.1+0.2, 0.3): {math.isclose(res, 0.3)}")
print(f"Разница: {abs(res - 0.3):.2e}")

print("\n4. Катастрофическое сокращение")
a = 1.000000000000001
b = 1.000000000000000
print(f"a - b = {a - b} (ожидали 1e-15)")

print("\n5. Накопление в цикле")
total = 0.0
for _ in range(1_000_000):
    total += 0.1
print(f"Цикл (1 млн раз по 0.1): {total}")
print(f"Ошибка: {abs(total - 100_000.0):.3e}")

import math
vals = [0.1] * 1_000_000
fsum_val = math.fsum(vals)
print(f"math.fsum: {fsum_val}")
print(f"Ошибка fsum: {abs(fsum_val - 100_000.0):.3e}")

print("\n6. Decimal")
getcontext().prec = 50
print(f"Decimal('0.1') + Decimal('0.2') = {Decimal('0.1') + Decimal('0.2')}")
print(f"Decimal('1') / Decimal('3') = {Decimal('1') / Decimal('3')}")

print("\n7. Границы float")
print(f"1e308 * 10 = {1e308 * 10}")
print(f"1e-324 = {1e-324}")

try:
    res = 0.0 / 0.0
except ZeroDivisionError:
    print("0.0 / 0.0 = ZeroDivisionError (в чистом Python)")
    
import numpy as np
print(f"np.float64(0.0) / np.float64(0.0) = {np.float64(0.0) / np.float64(0.0)}")

print("\n8. Мини-задание: relative_error")

def relative_error(approx, exact):
    if exact == 0:
        return float('inf')
    return abs(approx - exact) / abs(exact)

# Проверки
print(f"Пи: {relative_error(3.14, math.pi):.6f}")
print(f"0.1+0.2: {relative_error(0.1+0.2, 0.3):.6e}")
vals_sum = sum([0.1] * 1_000_000)
fsum_val = math.fsum([0.1] * 1_000_000)
print(f"Сумма 1 млн 0.1 (цикл): {relative_error(vals_sum, 100_000.0):.3e}")
print(f"Сумма 1 млн 0.1 (fsum): {relative_error(fsum_val, 100_000.0):.3e}")