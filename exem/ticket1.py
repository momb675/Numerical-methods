import matplotlib.pyplot as plt

def ticket1():
    f = lambda x: x**3 - x - 2
    a, b = 1.0, 2.0

    print(f"f(1) = {f(1):.4f}, f(2) = {f(2):.4f} -> смена знака, корень на [1, 2]")

    print(f"{'k':>3} | {'a':>8} | {'b':>8} | {'m':>8} | {'f(m)':>10} | {'b-a':>8}")
    print("-" * 60)

    for k in range(1, 4):
        m = (a + b) / 2
        fm = f(m)
        print(f"{k:>3} | {a:>8.4f} | {b:>8.4f} | {m:>8.4f} | {fm:>10.4f} | {b-a:>8.4f}")
        if f(a) * fm < 0:
            b = m
        else:
            a = m

    x = round(m, 3)
    print(f"\nОкруглённое приближение: x ≈ {x}")
    print(f"Абсолютная погрешность округления: Δ = {abs(x - m):.4f}")
    print(f"Относительная погрешность: δ = {abs(x - m) / abs(m) * 100:.2f}%")

    xs = [i * 0.05 for i in range(20, 41)]  # от 1.0 до 2.0
    ys = [f(x) for x in xs]

    plt.figure(figsize=(8, 5))
    plt.plot(xs, ys, 'b-', label='f(x) = x^3 - x - 2')
    plt.axhline(0, color='black', lw=0.8)
    plt.axvline(m, color='red', linestyle='--', label=f'приближение m={m:.3f}')
    plt.scatter([m], [fm], color='red', zorder=5)
    plt.grid(True, alpha=0.3)
    plt.title("Билет 1: Бисекция для x^3 - x - 2")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.tight_layout()
    plt.show()

ticket1()