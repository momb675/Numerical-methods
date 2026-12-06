import math
import numpy as np
import matplotlib.pyplot as plt
import mpmath as mp

mp.mp.dps = 50

print("="*60)
print("БЛОК 1. ОБУСЛОВЛЕННОСТЬ ЗАДАЧ")
print("="*60)

print("\nЗадача 1:")
print("1. f(x)=sqrt(x), x=1e-8: cond = 0.5")
print("2. f(x)=ln(x), x=1.001: cond = 1/ln(1.001) = 1000.5")
print("3. f(x)=x-1, x=1.000001: cond = |x / (x-1)| = 1000001")
print("4. f(x)=sqrt(x), x=pi/2: cond = 0.5")
print("Вывод: Самая опасная - задача 3 (вычитание близких чисел). У нее колоссальное число обусловленности.")

print("\nЗадача 3 (Кратные корни):")
print(f"{'eps':>8} | {'Сдвиг корня':>15} | {'Отношение сдвигов':>20}")
print("-" * 48)
prev_shift = None
for eps in [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]:
    shift = math.sqrt(eps)
    ratio = (shift / prev_shift) if prev_shift else 0
    print(f"{eps:>8.0e} | {shift:>15.2e} | {ratio:>20.2f}")
    prev_shift = shift
print("Вывод: При изменении свободного члена в 100 раз, корень сдвигается в 10 раз (корень из 100). Задача плохо обусловлена из-за кратности корня.")

print("\n" + "="*60)
print("БЛОК 2. УСТОЙЧИВОСТЬ АЛГОРИТМА")
print("="*60)

print("\nЗадача 5 (Квадратное уравнение):")
def solve_quad(a, b, c):
    # Плохой способ
    x1_bad = (-b + math.sqrt(b**2 - 4*a*c)) / (2*a)
    # Хороший способ
    x1_good = 2*c / (-b - math.sqrt(b**2 - 4*a*c))
    
    x_exact = mp.findroot(lambda x: a*x**2 + b*x + c, -1e-10)
    return float(x1_bad), float(x1_good), float(x_exact)

print(f"{'b':>8} | {'Ошибка (плохо)':>15} | {'Ошибка (хорошо)':>15}")
print("-" * 45)
for b in [1e3, 1e4, 1e12]:
    a, c = 1.0, 1.0
    bad, good, exact = solve_quad(a, b, c)
    err_bad = abs(bad - exact) / abs(exact)
    err_good = abs(good - exact) / abs(exact)
    print(f"{b:>8.0e} | {err_bad:>15.2e} | {err_good:>15.2e}")

print("\nЗадача 6 ((1-cos x)/x^2):")
def calc_1_minus_cos(x):
    bad = (1 - math.cos(x)) / x**2
    good = 2 * math.sin(x/2)**2 / x**2
    exact = float((1 - mp.cos(mp.mpf(x))) / mp.mpf(x)**2)
    return bad, good, exact

print(f"{'x':>8} | {'Ошибка (плохо)':>15} | {'Ошибка (хорошо)':>15}")
print("-" * 45)
for x in [1e-2, 1e-4, 1e-6, 1e-8]:
    bad, good, exact = calc_1_minus_cos(x)
    err_bad = abs(bad - exact) / abs(exact)
    err_good = abs(good - exact) / abs(exact)
    print(f"{x:>8.0e} | {err_bad:>15.2e} | {err_good:>15.2e}")

print("\nЗадача 7 (sqrt(x+1) - sqrt(x)):")
def calc_sqrt_diff(x):
    bad = math.sqrt(x+1) - math.sqrt(x)
    good = 1 / (math.sqrt(x+1) + math.sqrt(x))
    exact = float(mp.sqrt(mp.mpf(x)+1) - mp.sqrt(mp.mpf(x)))
    return bad, good, exact

print(f"{'x':>8} | {'Ошибка (плохо)':>15} | {'Ошибка (хорошо)':>15}")
print("-" * 45)
for x in [1e2, 1e4, 1e6, 1e8, 1e10]:
    bad, good, exact = calc_sqrt_diff(x)
    err_bad = abs(bad - exact) / abs(exact)
    err_good = abs(good - exact) / abs(exact)
    print(f"{x:>8.0e} | {err_bad:>15.2e} | {err_good:>15.2e}")

print("\n" + "="*60)
print("БЛОК 3. ПОСТАНОВКА ЭКСПЕРИМЕНТА")
print("="*60)

print("\nЗадача 10 (Источники ошибки):")
x = 1e8
bad_64 = math.sqrt(x+1) - math.sqrt(x)
good_32 = np.float32(1) / (np.sqrt(np.float32(x+1)) + np.sqrt(np.float32(x)))
good_64 = 1 / (math.sqrt(x+1) + math.sqrt(x))

exact = float(mp.sqrt(mp.mpf(x)+1) - mp.sqrt(mp.mpf(x)))
print(f"Эталон: {exact:.6e}")
print(f"(а) Плохой алгоритм float64: {bad_64:.6e} (Ошибка: {abs(bad_64-exact)/exact:.2e})")
print(f"(б) Хороший алгоритм float32: {good_32:.6e} (Ошибка: {abs(float(good_32)-exact)/exact:.2e})")
print(f"(в) Хороший алгоритм float64: {good_64:.6e} (Ошибка: {abs(good_64-exact)/exact:.2e})")

print("\nЗадача 12 (График ошибки в log-log):")
xs = np.logspace(5, 16, 8)
errs = []
for x in xs:
    bad = math.sqrt(x+1) - math.sqrt(x)
    exact = float(mp.sqrt(mp.mpf(x)+1) - mp.sqrt(mp.mpf(x)))
    errs.append(abs(bad - exact) / exact)

plt.figure()
plt.loglog(xs, errs, 'o-')
plt.title("Ошибка 'плохого' способа от x (sqrt(x+1)-sqrt(x))")
plt.xlabel("x")
plt.ylabel("Относительная ошибка")
plt.grid()
plt.show()

print("\nЗадача 13 (Воспроизводимость):")
import random
random.seed(42)
rand_list = [random.random() for _ in range(100000)]
sum_normal = sum(rand_list)
sum_fsum = math.fsum(rand_list)
print(f"sum(): {sum_normal:.15f}")
print(f"math.fsum(): {sum_fsum:.15f}")
print(f"Разница: {abs(sum_normal - sum_fsum):.2e}")

print("\nЗадача 14 (Границы представимости):")
vals = [1e300, 1e-200, float('inf'), float('nan')]
for v in vals:
    print(f"Значение: {v}, isinf: {math.isinf(v)}, isnan: {math.isnan(v)}")