import timeit
import tracemalloc
import matplotlib.pyplot as plt
import numpy as np

print("ЗАДАЧА 2: Три способа создать список квадратов")

N_values = [50_000, 200_000, 800_000]
methods = ["Цикл с append", "List comprehension", "Map + lambda"]

stmt_loop = "out = []\nfor i in range(N):\n    out.append(i*i)"
stmt_comp = "out = [i*i for i in range(N)]"
stmt_map  = "out = list(map(lambda i: i*i, range(N)))"
stmts = [stmt_loop, stmt_comp, stmt_map]

times_all = {m: [] for m in methods}
mem_all   = {m: [] for m in methods}

print(f"{'N':>9} | {'Метод':<20} | {'Время (мс)':>10} | {'Память (МБ)':>12}")
print("-" * 60)

for N in N_values:
    g = {"N": N}
    for name, stmt in zip(methods, stmts):
        t = min(timeit.repeat(stmt, globals=g, number=1, repeat=5))
        times_all[name].append(t * 1000)

        tracemalloc.start()
        exec(stmt, {"N": N})
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        mem_all[name].append(peak / (1024 * 1024))

        print(f"{N:>9} | {name:<20} | {t*1000:>10.2f} | {peak/(1024*1024):>12.2f}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# ax1 — время
for name in methods:
    ax1.plot(N_values, times_all[name], marker='o', label=name, lw=2)
ax1.set_xscale('log')
ax1.set_xlabel("Размер N")
ax1.set_ylabel("Время (мс)")
ax1.set_title("Время выполнения")
ax1.grid(True, alpha=0.3)
ax1.legend()

# ax2 — память (группированные столбцы)
x = np.arange(len(N_values))
width = 0.25
for i, name in enumerate(methods):
    ax2.bar(x + (i - 1) * width, mem_all[name], width, label=name, alpha=0.8)
ax2.set_xticks(x)
ax2.set_xticklabels([f"N={N}" for N in N_values])
ax2.set_ylabel("Пиковая память (МБ)")
ax2.set_title("Потребление памяти")
ax2.legend()
ax2.grid(True, axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig("hw2_squares.png", dpi=150, bbox_inches="tight")
plt.show()