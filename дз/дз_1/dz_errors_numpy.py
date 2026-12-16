import math
from decimal import Decimal, getcontext
import numpy as np

print("ЗАДАНИЕ: Погрешности, округление и накопление ошибок (dz1.pdf)")

# БЛОК 1. Абсолютная и относительная погрешность (задачи 1–5)

print("\n--- Задача 1. Ручной счёт ---")
pairs = [
    ("x=3.14 vs pi", 3.14, math.pi),
    ("x=2.718 vs e", 2.718, math.e),
    ("x=9.8 vs 9.81", 9.8, 9.81),
    ("x=0.333 vs 1/3", 0.333, 1/3),
]
for name, approx, exact in pairs:
    dx = abs(approx - exact)
    rel = dx / abs(exact) * 100
    print(f"  {name}: Δx = {dx:.6f}, δx = {rel:.4f}%")

print("\n--- Задача 2. Сравнение несопоставимых величин ---")
# мост: 1247 vs 1250; болт: 9.7 vs 10.0
dx_bridge = abs(1247 - 1250); rel_bridge = dx_bridge / 1250 * 100
dx_bolt   = abs(9.7 - 10.0); rel_bolt   = dx_bolt / 10.0 * 100
print(f"  Мост: Δx = {dx_bridge} м, δx = {rel_bridge:.2f}%")
print(f"  Болт: Δx = {dx_bolt:.1f} мм, δx = {rel_bolt:.1f}%")

print("\n--- Задача 3. Функция relative_error ---")
def relative_error(approx, exact):
    if exact == 0:
        return float('inf')
    return abs(approx - exact) / abs(exact)

for name, approx, exact in pairs:
    print(f"  {name}: relative_error = {relative_error(approx, exact):.6f}")

print("\n--- Задача 4. Обратная задача (x=47.3, отн. погрешность <= 0.1%) ---")
x = 47.3
low = x / 1.001
high = x / 0.999
print(f"  x* лежит в диапазоне: [{low:.4f}, {high:.4f}]")

print("\n--- Задача 5. Порог для датчиков ---")
# датчик А: Δ <= 0.3; датчик В: δ <= 0.5% => 0.005*T <= 0.3 => T <= 60
print("  Датчик В точнее, когда T <= 60 °C.")

# БЛОК 2. Значащие цифры и округление (задачи 6–9)

print("\n--- Задача 6. Подсчёт значащих цифр ---")
# Просто печатаем пояснения, т.к. это ручная задача
print("  0.004520 -> 4 значащие цифры (4.520e-3)")
print("  1200     -> неоднозначно (1.2e3 или 1.200e3)")
print("  1.200    -> 4 значащие цифры")
print("  10.03    -> 4 значащие цифры")
print("  0.03050  -> 4 значащие цифры (3.050e-2)")
print("  250000   -> неоднозначно (2.5e5 или 2.50000e5)")

print("\n--- Задача 7. Честная запись результата ---")
x = 4.738291
delta = 0.02
print(f"  x = {x}, Δ = {delta}")
print("  Оставляем до сотых (разряд погрешности): 4.74 ± 0.02 (3 значащие цифры).")
print("  Запись 4.738291 ± 0.02 — ложная точность.")

print("\n--- Задача 8. Округление и banker's rounding ---")
for v in [0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5]:
    print(f"  round({v}) = {round(v)}")
print("  Систематический сдвиг: при округлении «вверх» на 10^6 чисел с дробной частью .5 сумма сдвинется на +5e5, banker's rounding даёт ~0.")

print("\n--- Задача 9. Промежуточное округление — зло ---")
n_harm = 100
vals_exact = [1.0 / k for k in range(1, n_harm + 1)]
vals_rounded = [round(v, 3) for v in vals_exact]
S_exact_fsum = math.fsum(vals_exact)
S_rounded = sum(vals_rounded)
print(f"  Эталон (fsum): {S_exact_fsum:.10f}")
print(f"  С округлением до 3 знаков: {S_rounded:.10f}")
print(f"  ΔS = {abs(S_rounded - S_exact_fsum):.6f}, δS = {abs(S_rounded - S_exact_fsum)/S_exact_fsum*100:.4f}%")

# БЛОК 3. Накопление ошибки и Float-эксперименты (задачи 10–15)

print("\n--- Задача 10. Классика 0.1 + 0.2 ---")
res = 0.1 + 0.2
print(f"  0.1 + 0.2 = {res}")
print(f"  == 0.3: {res == 0.3}")
print(f"  math.isclose: {math.isclose(res, 0.3)}")
print(f"  Δ = {abs(res - 0.3):.2e}, δ = {abs(res - 0.3)/0.3*100:.2e}%")

print("\n--- Задача 11. Катастрофическая потеря точности ---")
a = 1 + 1e-15
b = 1
print(f"  a - b = {a - b} (ожидали 1e-15)")
# квадратное уравнение с b=1e8, c=1
b_coef = 1e8; c_coef = 1.0
disc = math.sqrt(b_coef**2 - 4*c_coef)
x_bad = (-b_coef + disc) / 2
x_good = 2*c_coef / (-b_coef - disc)
print(f"  Меньший корень (плохо): {x_bad:.6e}")
print(f"  Меньший корень (хорошо): {x_good:.6e}")

print("\n--- Задача 12. Накопление в цикле ---")
arr = [0.1] * 1_000_000
total_loop = 0.0
for v in arr:
    total_loop += v
total_sum = sum(arr)
total_fsum = math.fsum(arr)
print(f"  эталон 1e5: 100000.0")
print(f"  цикл:      {total_loop:.10f}, ошибка {abs(total_loop-1e5):.2e}")
print(f"  sum(arr):  {total_sum:.10f}, ошибка {abs(total_sum-1e5):.2e}")
print(f"  fsum(arr): {total_fsum:.10f}, ошибка {abs(total_fsum-1e5):.2e}")

print("\n--- Задача 13. Суммирование в правильном порядке ---")
# половина 1e-10, половина 1e6
small = [1e-10] * 500_000
big   = [1e6] * 500_000
s_small_first = sum(small) + sum(big)
s_big_first   = sum(big) + sum(small)
s_fsum = math.fsum(small + big)
print(f"  сначала маленькие: {s_small_first:.10f}")
print(f"  сначала большие:   {s_big_first:.10f}")
print(f"  fsum (эталон):     {s_fsum:.10f}")

print("\n--- Задача 14. Детектор накопления погрешности ---")
x = 1.0
for _ in range(10_000):
    x *= 1.0001
x_exact = math.exp(10_000 * math.log(1.0001))
print(f"  x (цикл):   {x:.12f}")
print(f"  x (эталон): {x_exact:.12f}")
print(f"  Δ = {abs(x - x_exact):.3e}")

print("\n--- Задача 15. Финансы: float vs Decimal ---")
getcontext().prec = 28
# 1e6 раз по 0.01
f_sum = 0.0
for _ in range(1_000_000):
    f_sum += 0.01
d_sum = Decimal('0.01') * Decimal('1000000')
print(f"  float:   {f_sum:.10f}")
print(f"  Decimal: {d_sum}")
print(f"  Расхождение: {abs(f_sum - float(d_sum)):.6f} руб.")

print("\n--- Задача 16 (бонус). Мин-исследование ---")
rng = np.random.default_rng(42)
arr_rand = rng.random(100_000)
m_loop = sum(arr_rand) / len(arr_rand)
m_fsum = math.fsum(arr_rand) / len(arr_rand)
m_np   = np.mean(arr_rand)
print(f"  mean (sum):   {m_loop:.16f}")
print(f"  mean (fsum):  {m_fsum:.16f}")
print(f"  mean (numpy): {m_np:.16f}")