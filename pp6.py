from itertools import permutations


def get_edges(binary_str, n):
    """Восстанавливает рёбра графа из двоичной строки"""
    edges = []
    bit = 0
    for i in range(n):
        for j in range(i + 1, n):
            if binary_str[bit] == '1':
                edges.append((i, j))
            bit += 1
    return edges


def get_code(edges, n, perm):
    """Считает код графа для конкретной перестановки вершин"""
    mapping = {old: new for old, new in enumerate(perm)}
    new_edges = set()
    for u, v in edges:
        a, b = mapping[u], mapping[v]
        new_edges.add((min(a, b), max(a, b)))

    code = ""
    for i in range(n):
        for j in range(i + 1, n):
            code += "1" if (i, j) in new_edges else "0"
    return int(code, 2)


# === Основная часть ===
number = 636363
binary = bin(number)[2:]
n = 4  # 6 бит = 4 вершины

# Дополняем до 6 бит и получаем рёбра
binary = binary.zfill(6)
edges = get_edges(binary, n)

# Ищем максимальный код перебором всех перестановок
max_code = 0
for perm in permutations(range(n)):
    code = get_code(edges, n, perm)
    if code > max_code:
        max_code = code

# Вывод результата
print(f"Число: {number}")
print(f"Максимальный код для этого графа: {max_code}")
print()
if number == max_code:
    print(" ДА,  является кодом Харари")
else:
    print(" НЕТ,  не является кодом Харари")