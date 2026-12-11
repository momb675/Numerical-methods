import math
import numpy as np
import matplotlib.pyplot as plt
import mpmath as mp

mp.mp.dps = 50

print("ЗАДАНИЕ: Устойчивость алгоритма")

print("\nПример A: Квадратное уравнение")
a, b, c = 1.0, 1e8, 1.0

# Плохой способ
disc = math.sqrt(b*b - 4*a*c)
x2_bad  = (-b + disc) / (2*a)

# Хороший способ
x2_good = (2*c) / (-b - disc)

# Эталон через mpmath
x2_exact = float((2*mp.mpf(c)) / (-mp.mpf(b) - mp.sqrt(mp.mpf(b)**2 - 4*mp.mpf(a)*mp.mpf(c))))

print(f"Плохо:  x2 = {x2_bad:.20e}")
print(f"Хорошо: x2 = {x2_good:.20e}")
print(f"Эталон: x2 = {x2_exact:.20e}")
print(f"Ошибка плохого: {abs(x2_bad - x2_exact)/abs(x2_exact)*100:.2f}%")

print("\n Пример B: (1 - cos x) / x^2")
def f_bad(x):
    return (1 - math.cos(x)) / (x**2)

def f_good(x):
    return 2 * (math.sin(x/2) / x)**2

xs_b = np.logspace(-2, -10, 5)
errs_bad = []
errs_good = []

print(f"{'x':>8} | {'Плохо':>12} | {'Хорошо':>12} | {'Ош.плохо':>10} | {'Ош.хор.':>10}")
print("-" * 65)
for x in xs_b:
    bad = f_bad(x)
    good = f_good(x)
    exact = float((1 - mp.cos(mp.mpf(x))) / (mp.mpf(x)**2))
    eb = abs(bad - exact) / abs(exact) if exact else 0
    eg = abs(good - exact) / abs(exact) if exact else 0
    errs_bad.append(eb if eb > 1e-16 else 1e-16)
    errs_good.append(eg if eg > 1e-16 else 1e-16)
    print(f"{x:>8.0e} | {bad:>12.5e} | {good:>12.5e} | {eb:>10.2e} | {eg:>10.2e}")

# График для Примера B (вывод на экран)
plt.figure(figsize=(8, 5))
plt.loglog(xs_b, errs_bad, 'o-', color='crimson', label='Плохой способ')
plt.loglog(xs_b, errs_good, 's-', color='steelblue', label='Хороший способ')
plt.xlabel("x (лог. шкала)")
plt.ylabel("Относительная ошибка (лог. шкала)")
plt.title("Ошибка для f(x) = (1-cos x)/x^2")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.show()

print("\nПример C: Сумма 1/k")
n = 100_000
arr = [1.0/k for k in range(1, n+1)]

naive = sum(arr)
fsum = math.fsum(arr)
reversed_sum = sum(reversed(arr))

print(f"Наивная сумма:     {naive:.15e}")
print(f"Обратная сумма:    {reversed_sum:.15e}")
print(f"fsum (эталон):     {fsum:.15e}")
print(f"Ошибка наивной:    {abs(naive - fsum):.2e}")
print(f"Ошибка обратной:   {abs(reversed_sum - fsum):.2e}")

print("\nМини-упражнение: sqrt(x+1) - sqrt(x)")

def sqrt_bad(x):
    return math.sqrt(x + 1) - math.sqrt(x)

def sqrt_good(x):
    return 1.0 / (math.sqrt(x + 1) + math.sqrt(x))

xs_ex = np.logspace(2, 14, 7)
errs_bad_ex = []
errs_good_ex = []

print(f"{'x':>10} | {'Плохо':>12} | {'Хорошо':>12} | {'Ош.плохо':>10} | {'Ош.хор.':>10}")
print("-" * 65)
for x in xs_ex:
    bad = sqrt_bad(x)
    good = sqrt_good(x)
    exact = float(mp.sqrt(mp.mpf(x)+1) - mp.sqrt(mp.mpf(x)))
    eb = abs(bad - exact) / abs(exact) if exact else 0
    eg = abs(good - exact) / abs(exact) if exact else 0
    errs_bad_ex.append(eb if eb > 1e-16 else 1e-16)
    errs_good_ex.append(eg if eg > 1e-16 else 1e-16)
    print(f"{x:>10.0e} | {bad:>12.5e} | {good:>12.5e} | {eb:>10.2e} | {eg:>10.2e}")

# График для Мини-упражнения (вывод на экран)
plt.figure(figsize=(8, 5))
plt.loglog(xs_ex, errs_bad_ex, 'o-', color='crimson', label='Плохой способ')
plt.loglog(xs_ex, errs_good_ex, 's-', color='steelblue', label='Хороший способ')
plt.xlabel("x (лог. шкала)")
plt.ylabel("Относительная ошибка (лог. шкала)")
plt.title("Ошибка для f(x) = sqrt(x+1) - sqrt(x)")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.show()