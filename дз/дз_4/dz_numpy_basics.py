import numpy as np

print("ЗАДАНИЕ: NumPy: массивы, формы, типы данных")

print("\n1. Что такое ndarray")
a = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12]])
print("a =\n", a)
print("shape:", a.shape)
print("ndim: ", a.ndim)
print("size: ", a.size)
print("dtype:", a.dtype)
print("strides:", a.strides)

print("\n2. Типы данных")
a_int = np.array([1, 2, 3])
print("a_int.dtype:", a_int.dtype)
print("a_int / 2:", a_int / 2, "| dtype:", (a_int / 2).dtype)
print("a_int // 2:", a_int // 2)

b = np.array([127], dtype=np.int8)
print("b + 1 (переполнение):", b + 1, "| dtype:", (b + 1).dtype)

x32 = np.float32(0.1)
x64 = np.float64(0.1)
print("float32(0.1) - 0.1 =", float(x32) - 0.1)
print("float64(0.1) - 0.1 =", float(x64) - 0.1)

print("\n3. Создание массивов")
print("zeros(2,3):\n", np.zeros((2, 3)))
print("ones(3):", np.ones(3))
print("full(2,2, 7):\n", np.full((2, 2), 7))
print("arange(0, 10, 2):", np.arange(0, 10, 2))
print("linspace(0, 1, 5):", np.linspace(0, 1, 5))
print("eye(3):\n", np.eye(3))

print("\n4. Формы и reshape")
a = np.arange(12)
print("a.shape:", a.shape)
b = a.reshape(3, 4)
print("b.shape:", b.shape)
c = a.reshape(2, 2, 3)
print("c.shape:", c.shape)

print("a.reshape(-1, 4).shape:", a.reshape(-1, 4).shape)

f = b.flatten()
r = b.ravel()
print("flatten возвращает копию (f.base is None):", f.base is None)
print("ravel возвращает view (r.base is not None):", r.base is not None)

M = np.arange(6).reshape(2, 3)
print("M.T.shape:", M.T.shape)
v = np.array([1, 2, 3])
print("v[:, None].shape:", v[:, None].shape)
print("np.squeeze(v[:, None]).shape:", np.squeeze(v[:, None]).shape)

print("\n5. Базовые операции")
a = np.array([1.0, 2.0, 3.0])
b = np.array([10.0, 20.0, 30.0])
print("a + b:", a + b)
print("a * b:", a * b)
print("a @ b:", a @ b)

M = np.arange(6).reshape(2, 3)
print("M.sum(axis=0):", M.sum(axis=0))
print("M.sum(axis=1):", M.sum(axis=1))

print("\n6. Индексация")
a = np.arange(10)
b = a[2:5]
b[0] = 999
print("a после изменения среза b[0]=999:", a) # изменился

a = np.arange(10)
c = a[2:5].copy()
c[0] = -1
print("a после изменения копии c[0]=-1:", a) # не изменился

a = np.array([1, -2, 3, -4, 5])
print("a[a < 0]:", a[a < 0])
a[a < 0] = 0
print("a после a[a<0]=0:", a)

print("\n7. Broadcasting")
a = np.array([1, 2, 3])            # (3,)
b = np.array([[10], [20], [30]])   # (3,1)
print("a + b:\n", a + b)

X = np.arange(12, dtype=float).reshape(4, 3)
means = X.mean(axis=0)
centered = X - means
print("centered.mean(axis=0):", centered.mean(axis=0))

print("\n8. Мини-упражнение")
# 1
a = np.arange(24).reshape(6, 4)
print("1. shape:", a.shape, "| ndim:", a.ndim, "| size:", a.size, "| dtype:", a.dtype)

# 2
b = a.reshape(4, 6).reshape(2, 3, 4).reshape(24)
print("2. reshape не изменил значения:", np.array_equal(a.ravel(), b))

# 3
col = a[:, 2]
col[0] = -1
print("3. view? изменение среза изменило оригинал:", a[0, 2] == -1)

# 4
a = np.arange(24).reshape(6, 4)
big = a[a > 10]
print("4. a[a>10] =", big)
print("   mean =", big.mean())

# 5
a = np.arange(24, dtype=float).reshape(6, 4)
row_means = a.mean(axis=1, keepdims=True)
centered = a - row_means
print("5. centered.shape =", centered.shape)
print("   сумма по строкам ≈ 0:", np.allclose(centered.sum(axis=1), 0))