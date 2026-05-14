from collections import deque

# 1. Задаем матрицу смежности из твоего задания
# Индексы 0..4 соответствуют вершинам V1..V5
matrix = [
    [0, 1, 0, 0, 1],  # V1
    [1, 0, 1, 0, 1],  # V2
    [0, 1, 0, 1, 0],  # V3
    [0, 0, 1, 0, 1],  # V4
    [1, 0, 0, 1, 0]  # V5
]

n = len(matrix)  # Количество вершин (5)

# 2. Преобразуем матрицу в список смежности (так удобнее обходить граф)
# Создаем словарь, где ключ — номер вершины (1..5), значение — список соседей
adj_list = {i: [] for i in range(1, n + 1)}

for i in range(n):
    for j in range(n):
        if matrix[i][j] == 1:
            # i+1 и j+1 потому что в коде индексы с 0, а вершины с 1
            adj_list[i + 1].append(j + 1)

# Выведем список соседей для проверки
print("Список смежности (кто с кем связан):")
for vertex, neighbors in adj_list.items():
    print(f"V{vertex}: {neighbors}")
print("-" * 30)


# 3. Алгоритм поиска в ширину (BFS)
def bfs(start_vertex):
    visited = [False] * (n + 1)  # Массив посещенных вершин
    queue = deque([start_vertex])  # Очередь
    visited[start_vertex] = True
    result = []

    while queue:
        vertex = queue.popleft()  # Берем первый элемент из очереди
        result.append(vertex)

        # Добавляем соседей в очередь
        # Сортируем соседей, чтобы обход был предсказуемым (по возрастанию)
        for neighbor in sorted(adj_list[vertex]):
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)

    return result


# 4. Алгоритм поиска в глубину (DFS)
# Используем рекурсию для простоты
def dfs_recursive(vertex, visited, result):
    visited[vertex] = True
    result.append(vertex)

    # Идем по соседям
    for neighbor in sorted(adj_list[vertex]):
        if not visited[neighbor]:
            dfs_recursive(neighbor, visited, result)


def dfs_start(start_vertex):
    visited = [False] * (n + 1)
    result = []
    dfs_recursive(start_vertex, visited, result)
    return result


# 5. Запуск и вывод результатов
start_node = 1  # Начинаем обход с первой вершины (V1)

print(f"BFS (поиск в ширину) начиная с V{start_node}:")
print(bfs(start_node))

print(f"\nDFS (поиск в глубину) начиная с V{start_node}:")
print(dfs_start(start_node))