import math
import numpy as np
import matplotlib.pyplot as plt

# Билет 1. Локализация и бисекция
def ticket1():
    # f(x)=x^3-x-2, [1,2], eps=1e-3
    # f(1)=-2<0, f(2)=4>0 => корень на [1,2]
    # Бисекция: 3 итерации; критерий |b-a|<eps vs |f(m)|<eps.
    # Округление до 3 значащих: Δ,δ.
    f = lambda x: x**3 - x - 2
    a, b = 1.0, 2.0
    for k in range(3):
        m = (a + b) / 2
        fm = f(m)
        print(f"k={k+1}: a={a}, b={b}, m={m}, f(m)={fm}")
        if f(a) * fm < 0: b = m
        else: a = m
    x = round(m, 3)
    print("Округление до 3 значащих:", x,
          "Δ=", abs(x-m), "δ=", abs(x-m)/abs(m)*100, "%")

# Билет 2. Метод Ньютона
def ticket2():
    # f(x)=x^2-2, x0=1.5 (2 итерации), затем x0=0.1.
    # Сравнить с sqrt(2): Δ,δ. Округление до 4 знаков на каждой итерации.
    f = lambda x: x**2 - 2
    df = lambda x: 2*x
    exact = math.sqrt(2)

    for x0 in (1.5, 0.1):
        x = x0
        for k in range(2):
            x = x - f(x)/df(x)
        print(f"x0={x0}: x={x}, Δ={abs(x-exact)}, δ={abs(x-exact)/exact*100}%")

    x = 1.5
    for k in range(2):
        x = round(x - f(x)/df(x), 4)
    print(f"С округлением до 4 знаков: x={x}, Δ={abs(x-exact)}")

# Билет 3. Метод секущих
def ticket3():
    # f(x)=x^2-2, (1,2) и (1,1.001), 2 итерации.
    # Объяснить неустойчивость при близких x0,x1. Сравнить с sqrt(2).
    f = lambda x: x**2 - 2
    exact = math.sqrt(2)
    for x0, x1 in ((1.0, 2.0), (1.0, 1.001)):
        a, b = x0, x1
        for k in range(2):
            fa, fb = f(a), f(b)
            x_new = b - fb*(b-a)/(fb-fa)
            a, b = b, x_new
        print(f"x0={x0}, x1={x1}: x={b}, δ={abs(b-exact)/exact*100}%")

# Билет 4. СЛАУ и Гаусс
def ticket4():
    # 0.0001x + y = 1; x + y = 2.
    # Решить без/с выбором главного элемента; невязка; объяснить малый ведущий элемент.
    # Без pivoting (делим на 0.0001):
    x_no = (1 - (2 - 1/0.0001)/(1 - 1/0.0001)) / 0.0001
    y_no = (2 - 1/0.0001)/(1 - 1/0.0001)
    print("без pivoting:", x_no, y_no)
    # С pivoting (меняем строки -> ведущий 1):
    y_p = (1 - 0.0001*2)/(1 - 0.0001)
    x_p = 2 - y_p
    print("с pivoting:", x_p, y_p)
    print("невязка:", abs(0.0001*x_p + y_p - 1))

# Билет 5. Метод Якоби
def ticket5():
    # 4x-y+z=7; -x+4y-z=1; x-y+4z=3. x0=0, 2 итерации.
    # Диагональное преобладание; невязка после 2-й итерации.
    A = np.array([[4., -1., 1.], [-1., 4., -1.], [1., -1., 4.]])
    b = np.array([7., 1., 3.])
    x = np.zeros(3)
    diag = np.diag(A)
    for k in range(2):
        x = (b - A @ x + diag*x) / diag
        print(f"k={k+1}: x={x}")
    print("невязка:", np.linalg.norm(A @ x - b))
    for i in range(3):
        d = abs(A[i,i]); off = sum(abs(A[i])) - d
        print(f"строка {i+1}: доминирует? {d > off}")

# Билет 6. Интерполяция Лагранжа
def ticket6():
    # x=[0,1,2,3], y=[1,3,2,5]. L(1.5). y(2)->2.01, сравнить.
    x = np.array([0., 1., 2., 3.])
    y = np.array([1., 3., 2., 5.])
    def lagrange(xn, yn, xv):
        r = 0.0
        for i in range(len(xn)):
            L = 1.0
            for j in range(len(xn)):
                if i != j: L *= (xv-xn[j])/(xn[i]-xn[j])
            r += yn[i]*L
        return r
    print("L(1.5) =", lagrange(x, y, 1.5))
    y2 = y.copy(); y2[2] = 2.01
    print("L(1.5) после y(2)=2.01 =", lagrange(x, y2, 1.5))

# Билет 7. Якоби в NumPy
def ticket7():
    # A=[[4,-1,1],[-1,4,-1],[1,-1,4]], b=[7,1,3], x0=0.
    # 3 итерации с векторизацией; A.sum(axis=0/1); невязка; доминирование.
    A = np.array([[4., -1., 1.], [-1., 4., -1.], [1., -1., 4.]])
    b = np.array([7., 1., 3.])
    x = np.zeros(3)
    print("shape:", A.shape, "dtype:", A.dtype)
    diag = np.diag(A)
    for k in range(3):
        x = (b - A @ x + diag*x) / diag
        print(f"k={k+1}: x={x}, residual={np.linalg.norm(A@x-b)}")
    print("axis0:", A.sum(axis=0), "axis1:", A.sum(axis=1))
    for i in range(3):
        d = abs(A[i,i]); off = sum(abs(A[i])) - d
        print(f"строка {i+1}: доминирует? {d > off}")

# Билет 8. Матрицы и np.linalg.solve
def ticket8():
    # A=[[1,2],[3,4]], b=[5,11]. solve, det, inv, cond.
    # Возмущение b=(5.01,11); график y=x^2 для x=-3..3.
    A = np.array([[1., 2.], [3., 4.]])
    b = np.array([5., 11.])
    x = np.linalg.solve(A, b)
    print("x:", x, "det:", np.linalg.det(A),
          "inv:\n", np.linalg.inv(A), "cond:", np.linalg.cond(A))
    x2 = np.linalg.solve(A, np.array([5.01, 11.]))
    print("x при b=(5.01,11):", x2)
    xs = np.array([-3,-2,-1,0,1,2,3])
    plt.plot(xs, xs**2, 'o-'); plt.grid(); plt.show()

# Билет 9. Локализация корней
def ticket9():
    # f(x)=e^x-3x на [0,2]: локализовать корни; 1 итерация бисекции;
    # округление до 3 знаков; Δ,δ; влияние широкого интервала.
    f = lambda x: math.exp(x) - 3*x
    print("f(0)=", f(0), "f(1)=", f(1), "f(2)=", f(2))
    # корни на [0,1] и [1,2]
    a, b = 0.0, 1.0
    m = (a+b)/2
    print("1 итерация: m=", m, "f(m)=", f(m))
    x = round(m, 3)
    print("округляем до 3: ", x, "Δ=", abs(x-m), "δ=", abs(x-m)/abs(m)*100, "%")

# Билет 10. Комбинированная задача
def ticket10():
    # 1) Ньютон e^x-3x на [0,1], x0=0.5, eps=1e-6.
    # 2) Гаусс с pivoting для 3x3; невязка; cond.
    # 3) Интерполяция таблицы (0,1,2,3)->(1,2,0,4) при x=1.5.
    f = lambda x: math.exp(x) - 3*x
    df = lambda x: math.exp(x) - 3
    x = 0.5
    for k in range(5):
        x = x - f(x)/df(x)
        print(f"Ньютон k={k+1}: x={x}")
        if abs(f(x)) < 1e-6: break

    A = np.array([[5.,1.,-1.],[1.,6.,1.],[-1.,1.,7.]])
    b = np.array([10.,12.,8.])
    xs = np.linalg.solve(A, b)
    print("СЛАУ:", xs, "невязка:", np.linalg.norm(A@xs-b),
          "cond:", np.linalg.cond(A))

    x = np.array([0.,1.,2.,3.])
    y = np.array([1.,2.,0.,4.])
    def lagrange(xn, yn, xv):
        r = 0.0
        for i in range(len(xn)):
            L = 1.0
            for j in range(len(xn)):
                if i != j: L *= (xv-xn[j])/(xn[i]-xn[j])
            r += yn[i]*L
        return r
    print("L(1.5):", lagrange(x, y, 1.5))

# Билет 11. МНК (линейная регрессия)
def ticket11():
    # x=0..4, y=1,3,4,6,7. Нормальная система для a,b; остатки, SSE; cond(A^T A).
    x = np.array([0.,1.,2.,3.,4.])
    y = np.array([1.,3.,4.,6.,7.])
    n = len(x)
    A_norm = np.array([[n, x.sum()], [x.sum(), (x*x).sum()]])
    b_norm = np.array([y.sum(), (x*y).sum()])
    a, b = np.linalg.solve(A_norm, b_norm)
    print("a=", a, "b=", b)
    e = y - (a + b*x)
    print("остатки:", e, "SSE:", (e**2).sum())
    print("cond(A^T A):", np.linalg.cond(A_norm))

if __name__ == "__main__":
    for t in (ticket1, ticket2, ticket3, ticket4, ticket5, ticket6,
              ticket7, ticket8, ticket9, ticket10, ticket11):
        t()