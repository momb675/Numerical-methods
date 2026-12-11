import timeit
import tracemalloc
import matplotlib.pyplot as plt
import numpy as np

print("ЗАДАЧА 1: Сравнение поиска в list и set")

n_values = [100, 1000, 10000]
time_list = []
time_set = []
target = -1  

# Подготовка statements для timeit
stmt_list = "target in data_list"
stmt_set = "target in data_set"

print(f"{'n':>6} | {'list (мкс)':>12} | {'set (мкс)':>12} | {'Ускорение':>10}")
print("-" * 50)

for n in n_values:
    data_list = list(range(n))
    data_set = set(range(n))
    globals_dict = {"target": target, "data_list": data_list, "data_set": data_set}
    
    # timeit для list
    times_l = timeit.repeat(stmt_list, globals=globals_dict, number=1000, repeat=5)
    t_list = (min(times_l) / 1000) * 1_000_000 
    
    # timeit для set
    times_s = timeit.repeat(stmt_set, globals=globals_dict, number=1000, repeat=5)
    t_set = (min(times_s) / 1000) * 1_000_000
    
    time_list.append(t_list)
    time_set.append(t_set)
    
    speedup = t_list / t_set
    print(f"{n:>6} | {t_list:>12.4f} | {t_set:>12.4f} | {speedup:>10.1f}x")

#График для Задачи 1 
fig1, ax = plt.subplots(figsize=(8, 5))
ax.plot(n_values, time_list, 'o-', color='crimson', linewidth=2, label='list (O(n))')
ax.plot(n_values, time_set, 's-', color='steelblue', linewidth=2, label='set (O(1))')
ax.set_xlabel("Размер коллекции (n)", fontsize=12)
ax.set_ylabel("Время (мкс, лог. шкала)", fontsize=12)
ax.set_title("Поиск в list vs set", fontsize=14)
ax.set_xscale('log')
ax.set_yscale('log')
ax.grid(True, which="both", alpha=0.3)
ax.legend()
plt.tight_layout()
plt.savefig("graph_task1.png", dpi=150)
plt.show()

print("\n")
print("ЗАДАЧА 2: Память для трёх способов создать список квадратов")

N_values = [100_000, 1_000_000]
methods = ["Цикл с append", "List comprehension", "Map + lambda"]

# Строки для timeit (многострочный код с \n)
stmt_loop = "out = []\nfor i in range(N):\n    out.append(i*i)"
stmt_comp = "out = [i*i for i in range(N)]"
stmt_map  = "out = list(map(lambda i: i*i, range(N)))"

stmts = [stmt_loop, stmt_comp, stmt_map]

times_all = {m: [] for m in methods}
mem_all   = {m: [] for m in methods}

print(f"{'N':>9} | {'Метод':<20} | {'Время (мс)':>10} | {'Память (МБ)':>12}")
print("-" * 60)

for N in N_values:
    globals_dict = {"N": N}
    for name, stmt in zip(methods, stmts):
        # Замер времени
        t = min(timeit.repeat(stmt, globals=globals_dict, number=1, repeat=5))
        times_all[name].append(t * 1000)  
        
        # Замер памяти
        tracemalloc.start()
        exec(stmt, {"N": N})
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        mem_all[name].append(peak / (1024 * 1024))  
        
        print(f"{N:>9} | {name:<20} | {t*1000:>10.2f} | {peak/(1024*1024):>12.2f}")

#График для Задачи 2 (2 подграфика)
fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# 1. График времени (линии)
for name in methods:
    ax1.plot(N_values, times_all[name], marker='o', label=name, linewidth=2)
ax1.set_xlabel("Размер данных (N)", fontsize=12)
ax1.set_ylabel("Время (мс)", fontsize=12)
ax1.set_title("Время выполнения", fontsize=14)
ax1.set_xscale('log')
ax1.grid(True, alpha=0.3)
ax1.legend()

# 2. График памяти (группированные столбцы)
x = np.arange(len(N_values))
width = 0.25
for i, name in enumerate(methods):
    ax2.bar(x + (i - 1) * width, mem_all[name], width, label=name, alpha=0.8)
ax2.set_xticks(x)
ax2.set_xticklabels([f"N={N}" for N in N_values])
ax2.set_ylabel("Пиковая память (МБ)", fontsize=12)
ax2.set_title("Потребление памяти", fontsize=14)
ax2.legend()
ax2.grid(True, axis='y', alpha=0.3)

plt.tight_layout()
plt.show()
