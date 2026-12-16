import timeit
import matplotlib.pyplot as plt

print("ЗАДАЧА 1: Поиск элемента — list vs set vs dict")

n_values = [100, 1_000, 10_000, 100_000]
time_list, time_set, time_dict = [], [], []
target = -1  # ищем отсутствующий элемент — худший случай для list

stmt_list = "target in data_list"
stmt_set = "target in data_set"
stmt_dict = "target in data_dict"

print(f"{'n':>8} | {'list (мкс)':>12} | {'set (мкс)':>12} | {'dict (мкс)':>12} | {'set/list':>10} | {'dict/list':>10}")
print("-" * 85)

for n in n_values:
    data_list = list(range(n))
    data_set = set(range(n))
    data_dict = {i: i for i in range(n)}
    g = {"target": target, "data_list": data_list, "data_set": data_set, "data_dict": data_dict}

    t_list = min(timeit.repeat(stmt_list, globals=g, number=1000, repeat=5)) / 1000 * 1e6
    t_set  = min(timeit.repeat(stmt_set,  globals=g, number=1000, repeat=5)) / 1000 * 1e6
    t_dict = min(timeit.repeat(stmt_dict, globals=g, number=1000, repeat=5)) / 1000 * 1e6

    time_list.append(t_list); time_set.append(t_set); time_dict.append(t_dict)
    print(f"{n:>8} | {t_list:>12.4f} | {t_set:>12.4f} | {t_dict:>12.4f} | {t_list/t_set:>10.1f} | {t_list/t_dict:>10.1f}")

# График с лог-шкалой по Y
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(n_values, time_list, 'o-', color='crimson', lw=2, label='list (O(n))')
ax.plot(n_values, time_set,  's-', color='steelblue', lw=2, label='set (O(1))')
ax.plot(n_values, time_dict, '^-', color='green', lw=2, label='dict (O(1))')
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlabel("Размер коллекции (n)")
ax.set_ylabel("Время (мкс, лог. шкала)")
ax.set_title("Поиск элемента: list vs set vs dict")
ax.grid(True, which="both", alpha=0.2)
ax.legend()
plt.tight_layout()
plt.show()