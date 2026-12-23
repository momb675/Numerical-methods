def ticket1():
    f = lambda x: x**3 - x - 2
    a, b = 1.0, 2.0
    print(f(1), f(2))  # -2, 4 -> корень на [1, 2]
    for k in range(3):
        m = (a + b) / 2
        fm = f(m)
        print(f"k={k+1}: m={m:.4f}, f(m)={fm:.4f}")
        if f(a) * fm < 0:
            b = m
        else:
            a = m
    x = round(m, 3)
    print("x ≈", x, "Δ =", abs(x - m), "δ =", abs(x - m) / abs(m) * 100, "%")
ticket1()