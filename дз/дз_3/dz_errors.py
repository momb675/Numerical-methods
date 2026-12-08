import numpy as np

# БЛОК 1. ndarray, shape, dtype

def task1():
    print("\n Задача 1")
    a = np.arange(60).reshape(3, 4, 5)
    print("shape:", a.shape)
    print("ndim:", a.ndim)
    print("size:", a.size)
    print("dtype:", a.dtype)
    print("strides:", a.strides)
    print("C_CONTIGUOUS:", a.flags['C_CONTIGUOUS'])

def task2():
    print("\n Задача 2")
    a = np.array([1, 2, 3, 4])
    print("a / 2:", a / 2, "| dtype:", (a / 2).dtype)
    print("a // 2:", a // 2, "| dtype:", (a // 2).dtype)
    print("a / 2.0:", a / 2.0)
    print("a.dtype:", a.dtype)
    
    b = np.array([1, 2, 3], dtype=np.int8)
    print("b + 127:", b + 127, "| dtype:", (b + 127).dtype)

def task3():
    print("\n Задача 3")
    err32 = float(np.float32(0.1)) - 0.1
    # Чтобы увидеть ошибку float64, берем 0.1 + 0.2 - 0.3
    err64 = float(np.float64(0.1) + np.float64(0.2) - np.float64(0.3))
    
    print(f"err32 (repr): {repr(err32)}")
    print(f"err64 (repr): {repr(err64)}")
    print(f"err32 (.20e): {err32:.20e}")
    print(f"err64 (.20e): {err64:.20e}")
    
    if err64 != 0:
        print(f"Во сколько раз err32 > err64: {abs(err32) / abs(err64):.2e}")

def task4():
    print("\n Задача 4")
    a = np.zeros((2, 3), dtype=np.float64)
    b = np.zeros((2, 3), dtype=np.float32)
    c = np.ones((2, 3), dtype=np.int16)
    d = np.full((2, 3), 7, dtype=np.uint8)
    for name, arr in [("a", a), ("b", b), ("c", c), ("d", d)]:
        print(f"{name}: dtype={arr.dtype}, nbytes={arr.nbytes}")
    
    bytes64 = 1000 * 1000 * 8
    bytes32 = 1000 * 1000 * 4
    print(f"Экономия на (1000, 1000): {bytes64 - bytes32} байт ({(bytes64-bytes32)/1024**2:.1f} МБ)")

# БЛОК 2. reshape, ravel, flatten, .T, newaxis

def task5():
    print("\n Задача 5")
    a = np.arange(24)
    shapes = [(4, 6), (2, 3, 4), (2, 2, 6), (24,)]
    current = a
    for shp in shapes:
        current = current.reshape(shp)
        print(f"shape: {current.shape}, данные сохранены: {np.array_equal(a, current.ravel())}")

def task6():
    print("\n Задача 6")
    M = np.arange(12).reshape(3, 4)
    f = M.flatten()
    r = M.ravel()
    print(f"f.base is None: {f.base is None}")
    print(f"r.base is not None: {r.base is not None}")
    
    f[0] = 999
    r[1] = 888
    print("M после изменений:\n", M)

def task7():
    print("\n Задача 7")
    v = np.arange(5)
    print("v[:, None] shape:", v[:, None].shape)
    print("v[None, :] shape:", v[None, :].shape)
    print("squeeze shape:", np.squeeze(v[:, None]).shape)
    
    A = np.arange(6).reshape(2, 3)
    print("A.T shape:", A.T.shape)
    print("A.T:\n", A.T)
    print("v[:, None] + v[None, :]:\n", v[:, None] + v[None, :])

def task8():
    print("\n Задача 8")
    A = np.arange(6).reshape(2, 3)
    B = A.T
    print(f"B.base is not None: {B.base is not None}")
    B[0, 1] = 999
    print("A после B[0,1]=999:\n", A)

# БЛОК 3. Операции, агрегации, axis

def task9():
    print("\n Задача 9")
    A = np.arange(6).reshape(2, 3)
    B = np.arange(6).reshape(3, 2)
    print("A @ B:\n", A @ B)
    print("A.T @ B.T:\n", A.T @ B.T)
    print("A * A:\n", A * A)
    try:
        A * B
    except ValueError as e:
        print("A * B вызывает ошибку:", e)
    
    D = np.diag([2, 3, 4])
    print("D * D:\n", D * D)
    print("D @ D:\n", D @ D)

def task10():
    print("\n Задача 10")
    M = np.arange(12).reshape(3, 4)
    print("M.sum(axis=0):", M.sum(axis=0))
    print("M.sum(axis=1):", M.sum(axis=1))
    print("M.mean(axis=0):", M.mean(axis=0))
    print("M.mean(axis=1):", M.mean(axis=1))
    print("M.argmax(axis=0):", M.argmax(axis=0))
    print("M.argmax(axis=1):", M.argmax(axis=1))

def task11():
    print("\n Задача 11")
    X = np.random.default_rng(42).normal(size=(5, 3))
    print("X.mean(axis=0) shape:", X.mean(axis=0).shape)
    print("X.mean(axis=0, keepdims=True) shape:", X.mean(axis=0, keepdims=True).shape)
    
    X_norm = (X - X.mean(axis=1, keepdims=True)) / X.std(axis=1, keepdims=True)
    print("Средние по строкам:", np.round(X_norm.mean(axis=1), 10))
    print("Std по строкам:", np.round(X_norm.std(axis=1), 10))

# БЛОК 4. Индексация, выборки, broadcasting
    
def task12():
    print("\n Задача 12")
    a = np.arange(10)
    b = a[2:5]
    b[0] = 999
    print("a после изменения среза:", a)
    
    a = np.arange(10)
    c = a[2:5].copy()
    c[0] = -1
    print("a после изменения копии:", a)

def task13():
    print("\n Задача 13")
    a = np.random.default_rng(0).normal(size=20)
    print(f"a[a > 0]: {len(a[a > 0])} элементов")
    print(f"a[(a > -1) & (a < 1)]: {len(a[(a > -1) & (a < 1)])} элементов")
    print("a[[0, 5, 10, 15]]:", np.round(a[[0, 5, 10, 15]], 3))
    print("a[np.abs(a) > 2]:", np.round(a[np.abs(a) > 2], 3))
    
    a[a < 0] = 0
    print("a после a[a<0]=0:", np.round(a, 3))

def task14():
    print("\n Задача 14")
    X = np.random.default_rng(1).normal(size=(100, 3))
    X_norm = (X - X.mean(axis=0)) / X.std(axis=0)
    print("Средние по столбцам:", np.round(X_norm.mean(axis=0), 10))
    print("Std по столбцам:", np.round(X_norm.std(axis=0), 10))
    
    diff = X_norm[:, None, :] - X_norm[None, :, :]
    D = np.sqrt((diff ** 2).sum(axis=2))
    print("D.shape:", D.shape)
    print("Диагональ ≈ 0:", np.allclose(np.diag(D), 0))
    print("Симметрична:", np.allclose(D, D.T))

def task15():
    print("\n Задача 15 ")
    rng = np.random.default_rng(42)
    raw = rng.normal(loc=20, scale=2, size=(30, 4))
    raw[7, 2] = 100
    
    print("1. shape:", raw.shape, "dtype:", raw.dtype, "size:", raw.size)
    
    mask = np.abs(raw - raw.mean(axis=0)) > 3 * raw.std(axis=0)
    print("2. Выбросов найдено:", np.sum(mask))
    
    raw_nan = raw.copy()
    raw_nan[mask] = np.nan
    col_mean = np.nanmean(raw_nan, axis=0)
    raw_fixed = np.where(mask, col_mean, raw)
    print("3. raw[7, 2] после замены:", raw_fixed[7, 2])
    
    raw_T = raw_fixed.T
    raw_back = raw_T.T
    print("4. Данные после .T и обратно не изменились:", np.array_equal(raw_fixed, raw_back))
    
    flat = raw_fixed.ravel()
    restored = flat.reshape(30, 4)
    print("5. Данные после ravel/reshape не изменились:", np.array_equal(raw_fixed, restored))
    
    print("6. Средние по датчикам:", np.round(raw_fixed.mean(axis=0), 3))
    print("   Std по датчикам:", np.round(raw_fixed.std(axis=0), 3))
    
    norm = (raw_fixed - raw_fixed.mean(axis=0)) / raw_fixed.std(axis=0)
    print("7. Средние после нормировки:", np.round(norm.mean(axis=0), 10))
    print("   Std после нормировки:", np.round(norm.std(axis=0), 10))

def task16():
    print("\nБонус (Задача 16)")
    print("Пример бага: использование * вместо @ для матричного умножения.")
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])
    print("A * B (баг):\n", A * B)
    print("A @ B (правильно):\n", A @ B)
    print("Решение: использовать @ для матричного умножения.")

if __name__ == "__main__":
    task1()
    task2()
    task3()
    task4()
    task5()
    task6()
    task7()
    task8()
    task9()
    task10()
    task11()
    task12()
    task13()
    task14()
    task15()
    task16()