import math
import random
import time
import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt
from decimal import Decimal, getcontext

mp.mp.dps = 50


# Блок 1. Обусловленность задач

def task_1():
    print("\nЗадача 1. Число обусловленности вручную")
    
    def cond_sqrt(x): return abs(0.5) 
    def cond_ln(x): return abs(1 / math.log(x))
    def cond_sub1(x): return abs(x / (x - 1))
    def cond_sqrt_pi(x): return abs(0.5)

    tasks = [
        ("f(x) = sqrt(x), x = 1e-8", cond_sqrt(1e-8)),
        ("f(x) = ln(x), x = 1.001", cond_ln(1.001)),
        ("f(x) = x - 1, x = 1.000001", cond_sub1(1.000001)),
        ("f(x) = sqrt(x), x = pi/2", cond_sqrt_pi(math.pi/2))
    ]
    
    for name, cond in tasks:
        print(f"{name:35} -> cond = {cond:.4e}")


def task_2():
    print("\nЗадача 2. Вычитание близких чисел")
    a = 1 + 1e-8
    b = 1.0
    f = a - b
    print(f"a = {a}, b = {b}")
    print(f"f = a - b = {f!r}")
    print(f"Ожидалось: 1e-8")
    print(f"Фактическое изменение: {abs(f - 1e-8):.2e}")
    print(f"Относительная погрешность: {abs(f - 1e-8) / 1e-8 * 100:.2f}%")


def task_3():
    print("\nЗадача 3. Кратные корни")
    print(f"{'eps':>10} | {'корень':>15} | {'сдвиг от 1':>15} | {'сдвиг/eps':>15}")
    print("-" * 65)
    for eps in [1e-2, 1e-4, 1e-6]:
        D = 4 - 4 * (1 - eps)
        x1 = (2 - math.sqrt(D)) / 2
        shift = abs(x1 - 1)
        print(f"{eps:>10.0e} | {x1:>15.8f} | {shift:>15.8e} | {shift/eps:>15.2e}")


def task_4():
    print("\nЗадача 4. Обусловленность vs устойчивость")
    x = 2.0
    exact = x**2
    unstable = math.exp(2 * math.log(x))
    print(f"Задача: f(x) = x^2 при x = {x}")
    print(f"Точный результат: {exact}")
    print(f"Устойчивый алгоритм (x*x): {x*x}")
    print(f"Неустойчивый алгоритм (exp(2*ln(x))): {unstable!r}")
    print(f"Ошибка неустойчивого: {abs(unstable - exact):.2e}")


# Блок 2. Устойчивость алгоритма

def task_5():
    print("\nЗадача 5. Квадратное уравнение")
    a, c = 1.0, 1.0
    print(f"{'b':>10} | {'Плохой корень':>20} | {'Хороший корень':>20} | {'Ошибка плохого':>15}")
    print("-" * 75)
    for b in [1e3, 1e4, 1e12]:
        disc = math.sqrt(b*b - 4*a*c)
        x_bad = (-b + disc) / (2*a)
        x_good = (2*c) / (-b - disc)
        x_exact = float((2*mp.mpf(c)) / (-mp.mpf(b) - mp.sqrt(mp.mpf(b)**2 - 4*mp.mpf(a)*mp.mpf(c))))
        
        err_bad = abs(x_bad - x_exact) / abs(x_exact) * 100
        err_good = abs(x_good - x_exact) / abs(x_exact) * 100
        
        print(f"{b:>10.0e} | {x_bad:>20.12e} | {x_good:>20.12e} | {err_bad:>14.2e}%")


def task_6():
    print("\nЗадача 6. (1 - cos x) / x^2")
    print(f"{'x':>10} | {'Плохой':>15} | {'Хороший':>15} | {'Ошибка плохого %':>18}")
    print("-" * 65)
    for x in [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]:
        bad = (1 - math.cos(x)) / x**2
        good = 2 * (math.sin(x/2) / x)**2
        exact = float((1 - mp.cos(mp.mpf(x))) / mp.mpf(x)**2)
        err_bad = abs(bad - exact) / abs(exact) * 100
        print(f"{x:>10.0e} | {bad:>15.8e} | {good:>15.8e} | {err_bad:>17.2e}%")


def task_7():
    print("\nЗадача 7. sqrt(x+1) - sqrt(x)")
    print(f"{'x':>10} | {'Плохой':>15} | {'Хороший':>15} | {'Ошибка плохого':>15}")
    print("-" * 65)
    for x in [1e2, 1e4, 1e6, 1e8, 1e10]:
        bad = math.sqrt(x + 1) - math.sqrt(x)
        good = 1 / (math.sqrt(x + 1) + math.sqrt(x))
        exact = float(1 / (mp.sqrt(mp.mpf(x) + 1) + mp.sqrt(mp.mpf(x))))
        err_bad = abs(bad - exact) / abs(exact) * 100
        print(f"{x:>10.0e} | {bad:>15.8e} | {good:>15.8e} | {err_bad:>15.2e}%")


def task_8():
    print("\nЗадача 8. log(1+x) / x")
    print(f"{'x':>10} | {'Плохой':>15} | {'Хороший':>15} | {'Ошибка плохого':>15}")
    print("-" * 65)
    for x in [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]:
        bad = math.log(1 + x) / x
        good = math.log1p(x) / x
        exact = float(mp.log(1 + mp.mpf(x)) / mp.mpf(x))
        err_bad = abs(bad - exact) / abs(exact) * 100
        print(f"{x:>10.0e} | {bad:>15.8e} | {good:>15.8e} | {err_bad:>15.2e}%")


def task_9():
    print("\nЗадача 9. Сумма 1/k")
    print(f"{'n':>10} | {'Плохо (цикл)':>15} | {'Хорошо (fsum)':>15} | {'Numpy':>15} | {'Ошибка цикла':>15}")
    print("-" * 80)
    for n in [10**5, 10**6, 10**7]:
        exact = float(mp.nsum(lambda k: 1/mp.mpf(k), [1, n]))
        s_loop = 0.0
        for k in range(1, n + 1):
            s_loop += 1.0 / k
        s_fsum = math.fsum(1.0 / k for k in range(1, n + 1))
        s_np = np.sum(1.0 / np.arange(1, n + 1))
        
        err_loop = abs(s_loop - exact) / exact * 100
        print(f"{n:>10.0e} | {s_loop:>15.8f} | {s_fsum:>15.8f} | {s_np:>15.8f} | {err_loop:>14.2e}%")


# Блок 3. Корректная постановка эксперимента

def task_10():
    print("\nЗадача 10. Разделение источников ошибки (на базе задачи 6)")
    x = 1e-8
    exact = float((1 - mp.cos(mp.mpf(x))) / mp.mpf(x)**2)
    
    bad = (1 - math.cos(x)) / x**2
    err_bad = abs(bad - exact) / abs(exact) * 100
    
    x32 = np.float32(x)
    bad32 = (1 - np.cos(x32)) / x32**2
    err_bad32 = abs(float(bad32) - exact) / abs(exact) * 100
    
    good = 2 * (math.sin(x/2) / x)**2
    err_good = abs(good - exact) / abs(exact) * 100

    print(f"Эталон: {exact:.15e}")
    print(f"1. Плохой алгоритм (float64):   {bad:.15e}, ошибка {err_bad:.2e}%")
    print(f"2. Плохой алгоритм (float32):   {bad32:.15e}, ошибка {err_bad32:.2e}%")
    print(f"3. Хороший алгоритм (float64):  {good:.15e}, ошибка {err_good:.2e}%")


def task_11():
    print("\nЗадача 11. Эталон - обязателен")
    x = 1e-8
    a = (1 - math.cos(x)) / x**2
    b = (math.sin(x) / x)**2 / (1 + math.cos(x))
    exact = float((1 - mp.cos(mp.mpf(x))) / mp.mpf(x)**2)
    
    print(f"Алгоритм 1: {a:.15e}")
    print(f"Алгоритм 2: {b:.15e}")
    print(f"Сравнение их между собой (==): {a == b}")
    print(f"Эталон (mpmath): {exact:.15e}")
    print(f"Ошибка 1: {abs(a-exact)/exact*100:.2e}%")
    print(f"Ошибка 2: {abs(b-exact)/exact*100:.2e}%")


def task_12():
    print("\nЗадача 12. Диапазон, а не одна точка")
    xs = np.logspace(5, 16, 8)
    errors = []
    
    for x in xs:
        bad = math.sqrt(x + 1) - math.sqrt(x)
        exact = float(1 / (mp.sqrt(mp.mpf(x) + 1) + mp.sqrt(mp.mpf(x))))
        err = abs(bad - exact) / abs(exact) if exact else 0
        errors.append(err)
        print(f"x = {x:.0e}, ошибка = {err:.2e}")

    plt.figure(figsize=(8, 5))
    plt.loglog(xs, errors, 'o-', label='Плохой алгоритм')
    plt.xlabel('x (log)')
    plt.ylabel('Относительная ошибка (log)')
    plt.title('Рост ошибки sqrt(x+1) - sqrt(x)')
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


def task_13():
    print("\nЗадача 13. Воспроизводимость")
    print(f"Python version: {__import__('sys').version.split()[0]}")
    print(f"Numpy version: {np.__version__}")
    print("Seed: 42")
    
    n = 10**5
    random.seed(42)
    arr_py = [random.random() for _ in range(n)]
    
    rng = np.random.default_rng(42)
    arr_np = rng.random(n)
    
    print(f"Первый запуск:")
    print(f"  sum()      = {sum(arr_py):.6f}")
    print(f"  math.fsum  = {math.fsum(arr_py):.6f}")
    print(f"  numpy.sum  = {np.sum(arr_np):.6f}")
    
    random.seed(42)
    arr_py2 = [random.random() for _ in range(n)]
    print(f"Повторный запуск random.seed(42) совпал: {arr_py == arr_py2}")


def task_14():
    print("\nЗадача 14. Границы представимости")
    vals = [1e300, 1e-200, float('inf'), float('nan'), 1e308 * 10]
    print(f"{'Значение':>15} | {'sum()':>20} | {'fsum()':>20} | {'numpy.sum':>20}")
    print("-" * 85)
    
    for v in vals:
        try:
            s_sum = str(sum([v, 1.0]))
        except Exception as e:
            s_sum = str(type(e).__name__)
        try:
            s_fsum = str(math.fsum([v, 1.0]))
        except Exception as e:
            s_fsum = str(type(e).__name__)
        try:
            s_np = str(np.sum([v, 1.0]))
        except Exception as e:
            s_np = str(type(e).__name__)
            
        print(f"{str(v):>15} | {s_sum:>20} | {s_fsum:>20} | {s_np:>20}")


def task_15():
    print("\nЗадача 15. Полный корректный эксперимент (на базе задачи 6)")
    print("Цель: показать неустойчивость вычисления (1-cos x)/x^2")
    
    xs = np.logspace(-1, -10, 8)
    print(f"{'x':>10} | {'Плохой':>15} | {'Хороший':>15} | {'Эталон':>15} | {'Err Bad %':>10} | {'Err Good %':>10}")
    print("-" * 90)
    
    for x in xs:
        bad = (1 - math.cos(x)) / x**2
        good = 2 * (math.sin(x/2) / x)**2
        exact = float((1 - mp.cos(mp.mpf(x))) / mp.mpf(x)**2)
        
        err_bad = abs(bad - exact) / abs(exact) * 100
        err_good = abs(good - exact) / abs(exact) * 100
        
        print(f"{x:>10.0e} | {bad:>15.8e} | {good:>15.8e} | {exact:>15.8e} | {err_bad:>10.2e} | {err_good:>10.2e}")


if __name__ == "__main__":
    for fn in [task_1, task_2, task_3, task_4, task_5, task_6, task_7, task_8,
               task_9, task_10, task_11, task_12, task_13, task_14, task_15]:
        fn()