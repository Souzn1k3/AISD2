
from itertools import permutations


# Матрица расстояний (сколько стоит проехать от города к городу)
matrix = [
    [0, 0, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

n = len(matrix)  # Количество городов (4)


# Функция для подсчета длины одного конкретного маршрута
def calculate_path_len(path):
    length = 0
    for i in range(len(path) - 1):
        # Берем текущий город и следующий
        current_city = path[i]
        next_city = path[i + 1]
        # Прибавляем расстояние из матрицы
        length += matrix[current_city][next_city]
    length += matrix[path[-1]][path[0]]
    return length



best_len = float('inf')
best_path = []  # Пустой список для лучшего маршрута


for p in permutations(range(1, n)):
    current_path = [0] + list(p)
    current_len = calculate_path_len(current_path)

    if current_len < best_len:
        best_len = current_len
        best_path = current_path

# 3. ВЫВОД РЕЗУЛЬТАТА
print("Лучший маршрут:", " -> ".join(map(str, best_path)) + f" -> {best_path[0]}")
print("Минимальная стоимость:", best_len)