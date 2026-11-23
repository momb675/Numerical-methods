import math
from decimal import Decimal, getcontext
import numpy as np



# Блок 1. Абсолютная и относительная погрешность

def task_1():
    print("Задача 1. Ручной счёт")
    pairs = [(3.14, 4.0), (2.718, 4.0), (9.8, 9.81), (0.333, 1 / 3)]
    print(f"{'x':>10} | {'x*':>12} | {'Δx':>12} | {'δx, %':>10}")
    print("-" * 52)
    for x, x_star in pairs:
        dx = abs(x - x_star)
        rel = dx / abs(x_star) * 100
        print(f"{x:>10} | {x_star:>12.10f} | {dx:>12.3e} | {rel:>10.4f}")


def task_2():
    print("Задача 2. Сравнение несопоставимых величин")
    data = [(1247.0, 1250.0, "мост, м"), (9.7, 10.0, "деталь, м")]
    for x, x_star, name in data:
        dx = abs(x - x_star)
        rel = dx / abs(x_star) * 100
        print(f"{name}: Δx = {dx:.3f}, δx = {rel:.3f}%")


def relative_error(approx, exact):
    if exact == 0:
        return float("inf") if approx != 0 else 0.0
    return abs(approx - exact) / abs(exact)


def task_3():
    print("Задача 3. Функция relative_error")
    print("relative_error(3.14, math.pi) =", relative_error(3.14, math.pi))
    print("relative_error(0.0, 0.0)     =", relative_error(0.0, 0.0))
    print("relative_error(1.0, 0.0)     =", relative_error(1.0, 0.0))
    print("relative_error(0.0, 1.0)     =", relative_error(0.0, 1.0))


def task_4():
    print("Задача 4. Обратная задача")
    x = 47.3
    delta = 0.001
    lo = x / (1 + delta)
    hi = x / (1 - delta)
    print(f"x = {x}, δx <= 0.1%")
    print(f"x* ∈ [{lo:.3f}, {hi:.3f}]")


def task_5():
    print("Задача 5. Датчик A (0.3 °C) vs B (0.5%)")
    T_crit = 0.3 / 0.005
    print(f"B точнее при |T| < {T_crit:.1f} °C")
    for T in [10, 30, 60, 100]:
        errA = 0.3
        errB = 0.005 * T
        who = "A" if errA < errB else "B"
        print(f"  T={T:>4} °C: errA={errA:.2f}, errB={errB:.2f} → точнее {who}")


# Блок 2. Значащие цифры и округление

def count_sig_figs(num_str):
    s = num_str.strip().lstrip("-+").replace(",", ".")
    if "e" in s.lower():
        s = s.lower().split("e")[0]
    digits = s.replace(".", "").lstrip("0")
    return len(digits) if digits else 0


def task_6():
    print( "Задача 6. Значащие цифры")
    numbers = ["0.004520", "1200", "1.200", "10.03", "0.03050", "250000"]
    print(f"{'число':>12} | {'значащих':>9} | {'экспонента':>16}")
    print("-" * 45)
    for s in numbers:
        n = count_sig_figs(s)
        val = float(s.replace(",", "."))
        exp = f"{val:.{max(n - 1, 0)}e}"
        print(f"{s:>12} | {n:>9} | {exp:>16}")


def task_7():
    print("Задача 7. Чистая запись результата")
    x = 4.730291
    dx = 0.02
    x_round = round(x, 2)
    print(f"x = {x}, Δ = {dx}")
    print(f"Корректная запись: x = {x_round:.2f} ± {dx:.2f}")
    n = count_sig_figs(f"{x_round:.2f}")
    print(f"Осталось значащих цифр: {n}")


def task_8():
    print ("Задача 8. Округление и banker's rounding")
    vals = [0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5]
    print("round:", [round(v) for v in vals])

    N = 1_000_000
    rng = np.random.default_rng(42)
    frac = rng.integers(0, 2, size=N).astype(float) * 0.5
    k = rng.integers(0, 1000, size=N).astype(float)
    nums = k + frac
    banker = np.round(nums)
    naive_up = np.floor(nums + 0.5)
    shift = (naive_up - banker)
    print(f"Средний сдвиг «вверх» минус banker на {N} чисел: {shift.mean():+.4f}")
    print(f"Суммарный сдвиг: {shift.sum():+.1f}")


def task_9():
    print("Задача 9. Промежуточное округление (сумма 1/k)")
    n = 100
    exact = math.fsum(1.0 / k for k in range(1, n + 1))
    a = 0.0
    for k in range(1, n + 1):
        a += 1.0 / k
    b = 0.0
    for k in range(1, n + 1):
        b += round(1.0 / k, 3)
    dA = abs(a - exact)
    dB = abs(b - exact)
    print(f"эталон (fsum) = {exact:.15f}")
    print(f"(a) без округления     = {a:.15f},  Δ = {dA:.3e}")
    print(f"(b) с округлением до 3 = {b:.15f},  Δ = {dB:.3e}")
    ratio = dB / dA if dA else float("inf")
    print(f"Ошибка (b) больше в {ratio:.1f} раз")


# Блок 3. Накопление ошибок

def task_10():
    print("Задача 10. 0.1 + 0.2")
    s = 0.1 + 0.2
    print(f"0.1 + 0.2 = {s!r}")
    print(f"сравнение с 0.3 через ==: {s == 0.3}")
    print(f"math.isclose: {math.isclose(s, 0.3, rel_tol=1e-12)}")
    dx = abs(s - 0.3)
    rel = dx / 0.3 * 100
    print(f"Δ = {dx:.3e}, δ = {rel:.3e}%")


def task_11():
    print("Задача 11. Катастрофическая потеря точности")
    a = 1 + 1e-12
    b = 1.0
    diff = a - b
    print(f"a = 1 + 1e-12 = {a!r}")
    print(f"a - b = {diff!r}  (ожидали 1e-12)")
    rel = abs(diff - 1e-12) / 1e-12 * 100
    print(f"Относительная погрешность результата: {rel:.2f}%")

    print("\nКвадратное уравнение x² - 1e8·x + 1 = 0")
    bq, cq = 1e8, 1.0
    disc = math.sqrt(bq * bq - 4 * cq)
    x_big_bad = (bq + disc) / 2
    x_small_bad = (bq - disc) / 2
    x_small_good = (2 * cq) / (bq + disc)
    print(f"больший корень: {x_big_bad:.15e}")
    print(f"меньший (плохо): {x_small_bad:.15e}")
    print(f"меньший (хорошо): {x_small_good:.15e}")
    print(f"истинный меньший ≈ {1/bq:.15e}")


def task_12():
    print("Задача 12. Накопление в цикле")
    n = 1_000_000
    vals = [0.1] * n
    exact = Decimal("0.1") * n

    total_loop = 0.0
    for v in vals:
        total_loop += v

    total_sum = sum(vals)
    total_fsum = math.fsum(vals)

    target = float(exact)
    print(f"эталон (Decimal) = {target!r}")
    print(f"{'способ':>12} | {'результат':>22} | {'Δ':>10} | {'δ, %':>10}")
    print("-" * 62)
    for name, val in [("цикл", total_loop), ("sum", total_sum), ("math.fsum", total_fsum)]:
        d = abs(val - target)
        r = d / target * 100 if target else 0
        print(f"{name:>12} | {val!r:>22} | {d:>10.3e} | {r:>10.3e}")


def task_13():
    print("Задача 13. Суммирование в правильном порядке")
    n_small = 1_000_000
    n_big = 500_000
    small = [1e-6] * n_small
    big = [1e6] * n_big

    exact = Decimal("1e-6") * n_small + Decimal("1e6") * n_big

    s_a = 0.0
    for v in small:
        s_a += v
    for v in big:
        s_a += v

    s_b = 0.0
    for v in big:
        s_b += v
    for v in small:
        s_b += v

    target = float(exact)
    print(f"эталон = {target!r}")
    print(f"(a) маленькие→большие: {s_a!r}, Δ = {abs(s_a-target):.3e}")
    print(f"(b) большие→маленькие: {s_b!r}, Δ = {abs(s_b-target):.3e}")


def task_14():
    print("Задача 14. Детектор накопления погрешности")
    exact = math.exp(10000 * math.log(1.0001))
    x = 1.0
    errors = []
    for i in range(1, 10001):
        x *= 1.0001
        if i in (1, 10, 100, 1000, 10000):
            rel = abs(x - math.exp(i * math.log(1.0001))) / math.exp(i * math.log(1.0001))
            errors.append((i, rel))

    print(f"эталон x_10000 = {exact:.15e}")
    print(f"получено       = {x:.15e}")
    print("Зависимость относительной ошибки от номера шага:")
    for i, rel in errors:
        print(f"  шаг {i:>5}: δ = {rel:.3e}")


def task_15():
    print("Задача 15. Финансы: float vs Decimal")
    amount_float = 0.1
    n = 10_000_000
    total_float = amount_float * n

    getcontext().prec = 28
    total_dec = Decimal("0.1") * n

    print(f"float:   0.1 × {n:,} = {total_float!r}")
    print(f"Decimal: 0.1 × {n:,} = {total_dec}")
    print(f"разница: {abs(total_float - float(total_dec)):.6e}")


def task_16():
    print("Задача 16. Мини-исследование: среднее")
    rng = np.random.default_rng(42)
    x = rng.random(1_000_000)

    s_fsum = math.fsum(x)
    mean_fsum = s_fsum / len(x)
    mean_np = x.mean()

    s_loop = 0.0
    for v in x:
        s_loop += v
    mean_loop = s_loop / len(x)

    print(f"{'способ':>12} | {'среднее':>22} | {'δ от fsum':>12}")
    print("-" * 52)
    for name, val in [("numpy.mean", mean_np), ("цикл", mean_loop), ("math.fsum", mean_fsum)]:
        d = abs(val - mean_fsum)
        print(f"{name:>12} | {val:.18f} | {d:.3e}")

    eps = np.finfo(np.float64).eps
    print(f"\nmachine eps = {eps:.3e}")


if __name__ == "__main__":
    for fn in [task_1, task_2, task_3, task_4, task_5,
               task_6, task_7, task_8, task_9,
               task_10, task_11, task_12, task_13,
               task_14, task_15, task_16]:
        fn()