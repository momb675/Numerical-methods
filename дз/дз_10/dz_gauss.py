import numpy as np

def print_augmented(A, b, title=""):
    if title: print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = "  ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")

def gauss_solve(A, b, verbose=True, eps=1e-12, pivot=True):
    A = [row[:] for row in A]
    b = b[:]
    n = len(A)
    swaps = 0
    
    if verbose: print_augmented(A, b, "Исходная расширенная матрица [A | b]")
    
    for k in range(n):
        if pivot:
            p = max(range(k, n), key=lambda i: abs(A[i][k]))
            if abs(A[p][k]) < eps:
                raise ValueError("Матрица вырождена или близка к вырожденной")
            if p != k:
                A[k], A[p] = A[p], A[k]
                b[k], b[p] = b[p], b[k]
                swaps += 1
                if verbose: 
                    print(f"\nШаг {k+1}: меняем строки {k+1} и {p+1}")
                    print_augmented(A, b)
        else:
            if abs(A[k][k]) < eps:
                raise ValueError(f"Нулевой ведущий элемент на шаге {k+1}")

        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps: continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            if verbose: 
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} - ({factor:.4f}) * R{k+1}")
                print_augmented(A, b)
                
    x = [0.0] * n
    if verbose: print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose: print(f"x{i+1} = ({b[i]:.4f} - {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
        
    return x, swaps


print("ЗАДАЧА 1. Система 3x3 с pivoting")

A1 = [
    [2, 4, -2],
    [1, 3, 1],
    [3, 5, -3]
]
b1 = [2, 7, 1]

A1_np = np.array(A1, dtype=float)
print(f"det(A) = {np.linalg.det(A1_np):.4f}")

# Без pivoting
print("\nБЕЗ выбора ведущего элемента")
x_no_pivot, _ = gauss_solve(A1, b1, verbose=True, pivot=False)
print(f"\nРешение: {[round(v, 6) for v in x_no_pivot]}")

# С pivoting
print("\n С выбором ведущего элемента")
x_pivot, swaps = gauss_solve(A1, b1, verbose=True, pivot=True)
print(f"\nКоличество перестановок строк: {swaps}")
print(f"Решение: {[round(v, 6) for v in x_pivot]}")

# Сравнение с NumPy
x_np = np.linalg.solve(A1_np, np.array(b1, dtype=float))
print("\nСравнение с NumPy:")
print("Без pivoting:", np.allclose(x_no_pivot, x_np))
print("С pivoting:  ", np.allclose(x_pivot, x_np))
print("NumPy:", x_np)


# ЗАДАЧА 2. Диагональное преобладание и его потеря
print("ЗАДАЧА 2. Диагональное преобладание")

A_sys_A = [
    [10, 2, 1],
    [1, 8, 2],
    [2, 1, 12]
]
A_sys_B = [
    [1, 2, 10],
    [2, 8, 1],
    [12, 1, 2]
]
b_sys = [13, 11, 15]

def check_diag_dominance(A):
    for i in range(len(A)):
        diag = abs(A[i][i])
        off = sum(abs(A[i][j]) for j in range(len(A)) if j != i)
        print(f"  строка {i+1}: |{A[i][i]}| = {diag}, сумма остальных = {off} -> {'OK' if diag > off else 'НЕТ'}")

for name, A_c in [("Система A", A_sys_A), ("Система B", A_sys_B)]:
    print(f"\n{name}")
    print("Проверка диагонального преобладания:")
    check_diag_dominance(A_c)
    A_np = np.array(A_c, dtype=float)
    print(f"det(A) = {np.linalg.det(A_np):.4f}, cond(A) = {np.linalg.cond(A_np):.4f}")
    
    # Без pivoting
    try:
        x_no, _ = gauss_solve(A_c, b_sys, verbose=False, pivot=False)
        print(f"Без pivoting: {x_no}")
    except Exception as e:
        print(f"Без pivoting: ошибка ({e})")
        
    # С pivoting
    x_piv, _ = gauss_solve(A_c, b_sys, verbose=False, pivot=True)
    x_np_sys = np.linalg.solve(A_np, np.array(b_sys, dtype=float))
    print(f"С pivoting:   {x_piv}")
    print(f"NumPy:        {x_np_sys}")
    print(f"Совпадает с NumPy (с pivoting): {np.allclose(x_piv, x_np_sys)}")