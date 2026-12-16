import math
import numpy as np
import matplotlib.pyplot as plt
import mpmath as mp
import sys

mp.mp.dps = 50

print("ЗАДАНИЕ: Устойчивость алгоритма (dz2.pdf, 16 задач)")
print("\n--- Задача 1. Число обусловленности вручную ---")
# cond = |x * f'(x) / f(x)|
tasks_cond = [
    ("f=sqrt(x), x=1e-8", 1e-8 * (0.5 / math.sqrt(1e-8)) / math.sqrt(1e-8)),
    ("f=ln(x), x=1.001", 1.001 * (1 / 1.001) / math.log(1.001)),
    ("f=x-1, x=1.000001", 1.000001 * 1 / (1.000001 - 1)),
    ("f=sin(x), x=pi/2", (math.pi/2) * math.cos(math.pi/2) / math.sin(math.pi/2)),
]
for name, c_val in tasks_cond:
    print(f"  {name}: cond = {c_val:.4f}")

print("\n--- Задача 2. Вычитание близких чисел ---")
a2 = 1 + 1e-8
b2 = 1.0
delta_a = 1e-9
f_val = a2 - b2
f_new = (a2 + delta_a) - b2
delta_f = f_new - f_val
print(f"  a = 1+1e-8, b = 1, f = a-b = {f_val:.10e}")
print(f"  Изменение a на {delta_a}: изменение f = {delta_f:.10e}")
print(f"  Отношение |delta_f / (delta_a/a)| = {abs(delta_f / (delta_a / a2)):.4e}")
# Аналитически cond_a = |a / (a-b)| = (1+1e-8)/1e-8 = 1e8+1
print(f"  Аналитически cond_a = |a/(a-b)| = {abs(a2/f_val):.4e}")

print("\n--- Задача 3. Кратные корни (x^2 - 2x + 1 = 0) ---")
prev_shift = None
for eps in [1e-2, 1e-4, 1e-6]:
    # (x-1)^2 = eps => x = 1 + sqrt(eps)
    shift = math.sqrt(eps)
    ratio = shift / prev_shift if prev_shift else float('nan')
    print(f"  eps={eps:.0e}: сдвиг корня = {shift:.6e}, отношение сдвигов = {ratio:.2f}")
    prev_shift = shift

print("\n--- Задача 4. Свой пример (хорошо обусловлена, но неустойчивый алгоритм) ---")
# Задача: вычислить e^x - 1 при малых x.
# Сама задача хорошо обусловлена (cond ~ 1), но прямой алгоритм math.exp(x) - 1 неустойчив (вычитание близких к 1).
def expm1_bad(x): return math.exp(x) - 1
def expm1_good(x): return math.expm1(x) # встроенная устойчивая функция

x_test4 = [1e-5, 1e-8, 1e-12]
print(f"  {'x':>8} | {'bad':>14} | {'good':>14} | {'эталон':>14}")
print("-" * 58)
for x in x_test4:
    b = expm1_bad(x)
    g = expm1_good(x)
    ex = float(mp.expm1(mp.mpf(x)))
    print(f"  {x:>8.0e} | {b:>14.6e} | {g:>14.6e} | {ex:>14.6e}")

print("\n--- Задача 5. Квадратное уравнение (a=1, c=1) ---")
a5, c5 = 1.0, 1.0
print(f"  {'b':>8} | {'ошибка плохого':>16} | {'ошибка хорошего':>16}")
print("-" * 46)
for b5 in [1e4, 1e8, 1e12]:
    disc = math.sqrt(b5**2 - 4*a5*c5)
    x_bad = (-b5 + disc) / (2*a5)
    x_good = (2*c5) / (-b5 - disc)
    x_exact = float((2*mp.mpf(c5)) / (-mp.mpf(b5) - mp.sqrt(mp.mpf(b5)**2 - 4*mp.mpf(a5)*mp.mpf(c5))))
    eb = abs(x_bad - x_exact) / abs(x_exact)
    eg = abs(x_good - x_exact) / abs(x_exact)
    print(f"  {b5:>8.0e} | {eb:>16.3e} | {eg:>16.3e}")

print("\n--- Задача 6. f(x) = (1 - cos x)/x^2 ---")
def f6_bad(x): return (1 - math.cos(x)) / (x**2)
def f6_good(x): return 2 * (math.sin(x/2) / x)**2

xs6 = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
errs6_bad, errs6_good = [], []
print(f"  {'x':>8} | {'Плохо':>13} | {'Хорошо':>13} | {'Ош.плохо':>10} | {'Ош.хор.':>10}")
print("-" * 64)
for x in xs6:
    bad, good = f6_bad(x), f6_good(x)
    exact = float((1 - mp.cos(mp.mpf(x))) / (mp.mpf(x)**2))
    eb = abs(bad - exact) / abs(exact)
    eg = abs(good - exact) / abs(exact)
    errs6_bad.append(eb if eb > 1e-16 else 1e-16)
    errs6_good.append(eg if eg > 1e-16 else 1e-16)
    print(f"  {x:>8.0e} | {bad:>13.5e} | {good:>13.5e} | {eb:>10.2e} | {eg:>10.2e}")

plt.figure(figsize=(8, 5))
plt.loglog(xs6, errs6_bad, 'o-', color='crimson', label='Плохой способ')
plt.loglog(xs6, errs6_good, 's-', color='steelblue', label='Хороший способ')
plt.xlabel("x (лог. шкала)")
plt.ylabel("Относительная ошибка (лог. шкала)")
plt.title("Задача 6: Ошибка для (1-cos x)/x^2")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.show()

print("\n--- Задача 7. sqrt(x+1) - sqrt(x) ---")
def f7_bad(x): return math.sqrt(x+1) - math.sqrt(x)
def f7_good(x): return 1.0 / (math.sqrt(x+1) + math.sqrt(x))

xs7 = [1e4, 1e6, 1e12, 1e14, 1e16]
print(f"  {'x':>8} | {'Плохо':>13} | {'Хорошо':>13} | {'Ош.плохо':>10} | {'Ош.хор.':>10}")
print("-" * 64)
errs7_bad = []
for x in xs7:
    bad, good = f7_bad(x), f7_good(x)
    exact = float(mp.sqrt(mp.mpf(x)+1) - mp.sqrt(mp.mpf(x)))
    eb = abs(bad - exact) / abs(exact)
    eg = abs(good - exact) / abs(exact)
    errs7_bad.append(eb)
    print(f"  {x:>8.0e} | {bad:>13.5e} | {good:>13.5e} | {eb:>10.2e} | {eg:>10.2e}")

print("\n--- Задача 8. ln(1+x) при малых x ---")
print(f"  {'x':>8} | {'math.log(1+x)':>15} | {'math.log1p(x)':>15} | {'Ош.плохо':>10} | {'Ош.хор.':>10}")
print("-" * 72)
for x in [1e-2, 1e-8, 1e-12, 1e-16]:
    bad = math.log(1 + x)
    good = math.log1p(x)
    exact = float(mp.log(1 + mp.mpf(x)))
    eb = abs(bad - exact) / abs(exact) if exact != 0 else 0
    eg = abs(good - exact) / abs(exact) if exact != 0 else 0
    print(f"  {x:>8.0e} | {bad:>15.8e} | {good:>15.8e} | {eb:>10.2e} | {eg:>10.2e}")

print("\n--- Задача 9. Сумма 1/k ---")
print(f"  {'n':>10} | {'ошибка naive':>14} | {'ошибка sum':>12} | {'ошибка fsum':>12}")
print("-" * 58)
for n in [10**5, 10**6, 10**7]:
    arr = [1.0/k for k in range(1, n+1)]
    naive = 0.0
    for v in arr:
        naive += v
    sum_val = sum(arr)
    fsum_val = math.fsum(arr)
    exact = float(mp.nsum(lambda k: 1/mp.mpf(k), [1, n]))
    print(f"  {n:>10} | {abs(naive-exact)/exact:>14.3e} | {abs(sum_val-exact)/exact:>12.3e} | {abs(fsum_val-exact)/exact:>12.3e}")

print("\n--- Задача 10. Разделение источников ошибки ---")
x10 = 1e-6
# (а) меняем x, фиксируем плохой алгоритм
err_10a = abs(f6_bad(1e-8) - float((1 - mp.cos(mp.mpf(1e-8)))/mp.mpf(1e-8)**2))
# (б) фиксируем x, меняем тип float32 vs float64
err_10b_32 = abs(float(np.float32(f6_good(x10))) - float((1 - mp.cos(mp.mpf(x10)))/mp.mpf(x10)**2))
err_10b_64 = abs(f6_good(x10) - float((1 - mp.cos(mp.mpf(x10)))/mp.mpf(x10)**2))
# (в) меняем алгоритм, фиксируем x
err_10c = abs(f6_bad(x10) - f6_good(x10))
print(f"  (а) плохой алгоритм при x=1e-8: ошибка = {err_10a:.3e}")
print(f"  (б) float32 vs float64 (хороший алгоритм, x=1e-6): ошибки {err_10b_32:.3e} vs {err_10b_64:.3e}")
print(f"  (в) плохой vs хороший (x=1e-6): расхождение = {err_10c:.3e}")

print("\n--- Задача 11. Сравнение float с float без эталона ---")
x11 = 1e-5
res1 = (1 - math.cos(x11)) / x11**2
res2 = 2 * (math.sin(x11/2) / x11)**2
exact11 = float((1 - mp.cos(mp.mpf(x11))) / mp.mpf(x11)**2)
print(f"  res1 (плохо) = {res1:.10e}")
print(f"  res2 (хорошо) = {res2:.10e}")
print(f"  res1 == res2: {res1 == res2}")
print(f"  эталон: {exact11:.10e}")
print(f"  ошибка res1: {abs(res1-exact11):.3e}")
print(f"  ошибка res2: {abs(res2-exact11):.3e}")

print("\n--- Задача 12. Диапазон x для sqrt(x+1)-sqrt(x) ---")
xs12 = np.logspace(2, 16, 8)
errs12 = []
for x in xs12:
    bad = f7_bad(x)
    exact = float(mp.sqrt(mp.mpf(x)+1) - mp.sqrt(mp.mpf(x)))
    errs12.append(abs(bad - exact)/abs(exact))
print(f"  Ошибка при x=1e2: {errs12[0]:.2e}, при x=1e16: {errs12[-1]:.2e}")
# Оценка наклона по двум крайним точкам
slope = (math.log10(errs12[-1]) - math.log10(errs12[0])) / (math.log10(xs12[-1]) - math.log10(xs12[0]))
print(f"  Оценка наклона прямой в log-log: {slope:.2f}")

print("\n--- Задача 13. Воспроизводимость (seed) ---")
import random
random.seed(42)
arr_r = [random.random() for _ in range(100_000)]
print(f"  Python {sys.version.split()[0]}, NumPy {np.__version__}, seed=42")
print(f"  random.seed(42) -> sum={sum(arr_r):.10f}, fsum={math.fsum(arr_r):.10f}")
rng_np = np.random.default_rng(42)
arr_np = rng_np.random(100_000)
print(f"  default_rng(42) -> sum={arr_np.sum():.10f}, np.mean={arr_np.mean():.10f}")

print("\n--- Задача 14. Границы представимости ---")
test_vals = [1e300, 1e-300, 0.0, 1e-320, float('inf'), float('nan')]
for v in test_vals:
    print(f"  v={v!r}: isnan={math.isnan(v) if isinstance(v, float) else False}, isinf={math.isinf(v) if isinstance(v, float) else False}")

print("\n--- Задача 15. Полный корректный эксперимент ---")
print("  Цель: показать неустойчивость (1-cos x)/x^2 при малых x.")
print(f"  {'x':>8} | {'bad':>12} | {'good':>12} | {'exact':>12} | {'err_bad':>10} | {'err_good':>10}")
print("-" * 76)
for x in np.logspace(-2, -10, 5):
    bad = f6_bad(x)
    good = f6_good(x)
    ex = float((1 - mp.cos(mp.mpf(x))) / mp.mpf(x)**2)
    eb = abs(bad - ex) / abs(ex)
    eg = abs(good - ex) / abs(ex)
    print(f"  {x:>8.0e} | {bad:>12.5e} | {good:>12.5e} | {ex:>12.5e} | {eb:>10.2e} | {eg:>10.2e}")