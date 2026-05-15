import time
import random
import math


class FenwickTree:
    def __init__(self, size):
        self.size = size
        #BIT использует 1-based индексацию, поэтому size + 1
        self.tree = [0] * (size + 1)
        self.data = [0] * size  #хранит исходные значения для удаления
        self.ops_count = 0      #cчётчик базовых операций

    def reset_ops(self):
        self.ops_count = 0

    def add(self, index, value):
        self.data[index] = value
        i = index + 1
        while i <= self.size:
            self.tree[i] += value
            i += i & (-i)       #переходим к следующему узлу
            self.ops_count += 1 #подсчет итерацию как 1

    def search(self, index):
        i = index + 1
        res = 0
        while i > 0:
            res += self.tree[i]
            i -= i & (-i)       # Движение к корню дерева
            self.ops_count += 1
        return res

    def delete(self, index):
        value = self.data[index]
        if value == 0:
            return
        i = index + 1
        while i <= self.size:
            self.tree[i] -= value
            i += i & (-i)
            self.ops_count += 1
        self.data[index] = 0


N = 10000
random.seed(42)
random_array = [random.randint(1, 1000) for _ in range(N)]
ft = FenwickTree(N)


add_times, add_ops = [], []
for i, val in enumerate(random_array):
    start = time.perf_counter()
    ft.add(i, val)
    end = time.perf_counter()
    add_times.append(end - start)
    add_ops.append(ft.ops_count)
    ft.reset_ops()

avg_add_time = sum(add_times) / N
avg_add_ops = sum(add_ops) / N


search_indices = random.sample(range(N), 100)
search_times, search_ops = [], []
for idx in search_indices:
    start = time.perf_counter()
    ft.search(idx)
    end = time.perf_counter()
    search_times.append(end - start)
    search_ops.append(ft.ops_count)
    ft.reset_ops()

avg_search_time = sum(search_times) / 100
avg_search_ops = sum(search_ops) / 100


delete_indices = random.sample(range(N), 1000)
delete_times, delete_ops = [], []
for idx in delete_indices:
    start = time.perf_counter()
    ft.delete(idx)
    end = time.perf_counter()
    delete_times.append(end - start)
    delete_ops.append(ft.ops_count)
    ft.reset_ops()

avg_delete_time = sum(delete_times) / 1000
avg_delete_ops = sum(delete_ops) / 1000



print("РЕЗУЛЬТАТЫ БЕНЧМАРКА")

print(f"Добавление:  Среднее время: {avg_add_time:.7f} с | Ср. операций: {avg_add_ops:.2f}")
print(f"Поиск:       Среднее время: {avg_search_time:.7f} с | Ср. операций: {avg_search_ops:.2f}")
print(f"Удаление:    Среднее время: {avg_delete_time:.7f} с | Ср. операций: {avg_delete_ops:.2f}")



theoretical_log = math.log2(N)
print("\nТЕОРЕТИЧЕСКАЯ ОЦЕНКА И СРАВНЕНИЕ:")
print("Сложность add/update:  O(log N)")
print("Сложность search/query: O(log N)")
print("Сложность delete:      O(log N) (реализуется как update с -value)")
print(f"\nТеоретическая высота дерева для N={N}: {theoretical_log:.2f}")
print(f"Фактическое среднее операций (добавление): {avg_add_ops:.2f}")
print(f"Фактическое среднее операций (поиск):    {avg_search_ops:.2f}")
print(f"Фактическое среднее операций (удаление): {avg_delete_ops:.2f}")

print(f"\nЗадание 7\n")

print(f"Добавление: Цикл while i <= size на каждой итерации прибавляет к i младший значащий бит (i & -i).\n"
      f"Это гарантированно увеличивает индекс, и максимальное количество шагов равно количество\n"
      f"битов в N, то есть ⌊log 2 N⌋ + 1.\n")

print(f"Поиск: Аналогично, но i -= i & -i. Индекс уменьшается, отбрасывая младшие биты.\n"
      f"Максимум log 2 N шагов до достижения 0.\n")

print(f"Удаление: В BIT нет прямого удаления. \n"
      f"Реализуется как add(idx, -value). \n"
      f"Сложность идентична add.")