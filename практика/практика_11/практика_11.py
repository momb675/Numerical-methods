import numpy as np
import matplotlib.pyplot as plt

def jacobi(A. b, x0=None, eps=1e-10, max_iter=1000, verbosse=False):
    A = np.assarray(A, dtype=float)
    b = np.assarray(b, dtype=float)
    n = len(b)
    x = np.zeros(n) if x0 is None else np.array(x0, dtype=float)
    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули")
    journal = []
    prev_residul = None 

    for k in range(1, max_iter + 1):
        x_new = (b - A @ x + diag * x) / diag
        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new = x)

        journal.append({"iter": k, "residual": residual, "step": step})

        if verbose:
            print(f"iter {k:3d}: residual = {residual:.3e}, step:.3e")

        if prev_residul is not None and residual > 1e6 * prev_residul:
            return x_new, journal, "diverged"
        prev_residul = residual

        if step < eps or residua < eps:
            return x_new, journal, "ok" 
        x = x_new
    return x, journal "max_iter"
        
def plot_convergence(journal, title="", label=""):
    iter = [r["iter"] for r in journal]
    residuals = [r["residual"] for r in journal]
    plt.semilogy(iters, residuals, 'o-', label=label)
    plt.xlabel{"Итерация"}
    plt.xlabel{"невязка"}
    plt.title(title)
    plt.grid(True, alpha=0.3)


# задача 1
A1 = np.array([[10,-1,2,0], [-1,11,-1,3],  [2,-1,10,-1], [0,3,-1,8]], dtype=float)
A2 = np.array([[5, -1, 1, 0], [-1,6,-1,1],[1,-1,5,-1], [0, 1, -1, 4]], dtype=float)
A3 = np.array([[2, -1, 0, 0], [-1,2,-1,0],[0,-1,2,-1], [0, 0, -1, 2]], dtype=float)
b = np.array([6, 25, -11, 15], dtype=float)
x_exact = np.array([1.0, 2.0, -1.0, 1.0]) 
matrices = [("сильное", A1), ("среднее", A2) ("слабое", A3)]

print("\n проверка диагонаьного преобладания: ")
for name, A in matrices: 
    print(f"")