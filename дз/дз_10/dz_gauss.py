import numpy as np
import math

# ФУНКЦИИ ИЗ МЕТОДИЧКИ
def print_augmented(A, b, title=""):
    if title: print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = "  ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")

def gauss_solve(A, b, verbose=True, eps=1e-12, pivot=True):
    """
    Решает СЛАУ методом Гаусса.
    pivot=True — с выбором ведущего элемента (частичный pivoting).
    pivot=False — без выбора.
    Возвращает: (решение, количество перестановок)
    """
    A = [row[:] for row in A]   # копия
    b = b[:]
    n = len(A)
    swaps = 0
    
    if verbose: print_augmented(A, b, "Исходная расширенная матрица [A | b]")
    
    #Прямой ход 
    for k in range(n):
        if pivot:
            # 1. Выбор ведущего элемента: ищем максимум по модулю
            p = max(range(k, n), key=lambda i: abs(A[i][k]))
            if abs(A[p][k]) < eps:
                raise ValueError("Матрица вырождена или близка к вырожденной")
            # 2. Меняем строки
            if p != k:
                A[k], A[p] = A[p], A[k]
                b[k], b[p] = b[p], b[k]
                swaps += 1
                if verbose: 
                    print(f"\nШаг {k+1}: меняем строки {k+1} и {p+1}")
                    print_augmented(A, b)
        else:
            # Без pivoting: просто проверяем, что элемент не ноль
            if abs(A[k][k]) < eps:
                raise ValueError(f"Нулевой ведущий элемент на шаге {k+1}")

        # 3. Исключаем элементы под диагональю
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps: continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            if verbose: 
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} - ({factor:.4f}) * R{k+1}")
                print_augmented(A, b)
                
    #Обратный ход
    x = [0.0] * n
    if verbose: print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose: print(f"x{i+1} = ({b[i]:.4f} - {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
        
    return x, swaps

# ЗАДАЧА 1. Система 4x4
print("ЗАДАЧА 1. Система 4x4")

A1 = [
    [1, 2, 3, 4],
    [2, 3, 4, 1],
    [3, 4, 1, 2],
    [4, 1, 2, 3]
]
b1 = [30, 25, 24, 27]

# 2. Проверка свойств матрицы
A1_np = np.array(A1, dtype=float)
print(f"det(A) = {np.linalg.det(A1_np):.4f}")
print(f"rank(A) = {np.linalg.matrix_rank(A1_np)}")
print(f"cond(A) = {np.linalg.cond(A1_np):.4f}")

# 3. Без выбора ведущего элемента
print("\n--- БЕЗ выбора ведущего элемента ---")
try:
    x_no_pivot, _ = gauss_solve(A1, b1, verbose=True, pivot=False)
    print(f"\nРешение: {[round(v, 6) for v in x_no_pivot]}")
except ValueError as e:
    print(f"Ошибка: {e}")

# 4. С выбором ведущего элемента
print("\n--- С выбором ведущего элемента ---")
x_pivot, swaps = gauss_solve(A1, b1, verbose=True, pivot=True)
print(f"\nКоличество перестановок строк: {swaps}")
print(f"Решение: {[round(v, 6) for v in x_pivot]}")

# 5. Сравнение с NumPy
x_np = np.linalg.solve(A1_np, np.array(b1, dtype=float))
print("\nСравнение с NumPy:")
print("Без pivoting:", np.allclose(x_no_pivot, x_np))
print("С pivoting:  ", np.allclose(x_pivot, x_np))

# ЗАДАЧА 2. Вырожденные матрицы
print("ЗАДАЧА 2. Вырожденные и почти вырожденные")

cases = [
    ("Случай A (вырожденная)", [[1, 2], [2, 4]], [3, 6]),
    ("Случай B (несовместная)", [[1, 2], [2, 4]], [3, 7]),
    ("Случай C (почти вырожденная)", [[1, 1], [1, 1.000001]], [2, 2.000001])
]

for name, A_c, b_c in cases:
    print(f"\n--- {name} ---")
    A_np = np.array(A_c, dtype=float)
    b_np = np.array(b_c, dtype=float)
    Ab_np = np.column_stack([A_np, b_np])
    
    # 1. Вычисление свойств
    det = np.linalg.det(A_np)
    rank_A = np.linalg.matrix_rank(A_np)
    rank_Ab = np.linalg.matrix_rank(Ab_np)
    cond = np.linalg.cond(A_np)
    
    print(f"det = {det:.2e}, rank(A) = {rank_A}, rank([A|b]) = {rank_Ab}, cond = {cond:.2e}")
    
    # 2. Кронекер-Капелли
    if rank_A < rank_Ab:
        print("Тип решения: нет решений")
    elif rank_A == rank_Ab < len(A_np):
        print("Тип решения: бесконечно много решений")
    else:
        print("Тип решения: единственное решение")
        
    # 3. Запуск gauss_solve
    try:
        x = gauss_solve(A_c, b_c, verbose=False, pivot=True)
        print("Результат gauss_solve:", x)
    except Exception as e:
        print(f"gauss_solve выдал ошибку: {e}")

# 4. Случай C с точным ответом и измененной правой частью
print("\nСлучай C: подробно")
A_C = [[1, 1], [1, 1.000001]]
b_C = [2, 2.000001]
x_C, _ = gauss_solve(A_C, b_C, verbose=False)
print(f"Решение (с b=2.000001): {x_C} (должно быть [1, 1])")

b_C_new = [2, 2.000002]
x_C_new, _ = gauss_solve(A_C, b_C_new, verbose=False)
print(f"Решение (с b=2.000002): {x_C_new}")