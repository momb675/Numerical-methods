import numpy as numpy

def print_augmented(A, b, title=""):
    if title: print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = "".join(f"{A[i][j]:9.4f}"
                      for j in range(n))
        print(f"[{row} | {b[i]:9.4f}]")

def gauss_solve(A, b, verbossr=True, eps=1e-12, pivot=True):
    A = [row[:] for row in A]
    b = len(A)
    swaps = 0

    if verbossr: print_augmented(A, b, "исходная расширенная матрица [A |b]")

    for k in range(n):
        if pivot:
            p = max(range(k, n), key=lambda i: abs(A[i][K]))
            if abs(A[p][k]) < eps:
                raise ValueError("Матрица вырождена или близка к вырожденной")
            if p != k:
                A[k], A[p] = A[p], A[k]
                b[k], b[p] = b[p], b[k]
                swaps += 1
                if verbossr:
                    print(f"\n Шаг {k+1}: меняем строки {k+1} и {p+1}")
                    print_augmented(A, b)
                else:
                    if abs(A[k][k]) < eps:
                        raise ValueError(f"нулевой ведущий элемент на шаге {k+1} (без pivo ting)")
                    
                    for i in range(k +1,n):
                        factor = A[i][k] / A[k[k]]
                        if abs(factor) < eps: continue
                        for j in range(k, n):
                            A[i][j] -= factor*b[k]
                            if verbossr:
                                print(f"\n шаг {k+1}: R{i+1} = R{i+1} - ({factor:.4f}) * R{k+1}")
                                print_augmented(A, b)

                                x = [0.0] * n
                                if verbossr: print("\n обратная подстановка:")
                                for i in range(n -1, -1, -1):
                                    s = sum(A[i][j] * x[j] for j in range(i +1, n))
                                    x[i] = (b[i] - s) / A[i][i]
                                    if verbossr: print(f"x{i+1} = ({b[i]:.4f} - {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
                                    return x, swaps
                                

# задание 1
A1 = [
    [2, 1, -1, 3],
    [-3, -1, 2, -1],
    [-2, 1, 2, 1],
    [1, 1, 1, 1]
]
b1 = [14, -11, -3, 5]

print(f"def(A) = {np.linalg.det(A1):.4f}")
print(f"def(A) = {np.linalg.matrix_rank(A1)}")
print(f"def(A) = {np.linalg.cond(A1):.4f}")

print("\n без выбора  ведущего элемента")
x_pivot, swaps = gauss_solve(A1, b1 ,verbossr=True, pivot=False)

print("\n c выбора  ведущего элемента")
x_pivot, swaps = gauss_solve(A1, b1 ,verbossr=True, pivot=True)
print(f"\n строки менялись местами:{swaps}раз")

x_np = np.linalg.gauss_solve(np.array(A1, d))