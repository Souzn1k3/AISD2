

import matplotlib.pyplot as plt



# Матрица смежности (5 вершин)
# 1 = есть ребро, 0 = нет ребра
adj_matrix = [
    [0, 0, 0, 1, 1],  # V1
    [0, 0, 1, 0, 0],  # V2
    [0, 1, 0, 1, 0],  # V3
    [1, 0, 1, 0, 1],  # V4
    [1, 0, 0, 1, 0]   # V5
]

# Матрица инцидентности (5 вершин × 4 ребра)
inc_matrix = [
    [1, 0, 0, 0],  # V1
    [0, 0, 0, 1],  # V2
    [0, 1, 0, 0],  # V3
    [0, 1, 1, 0],  # V4
    [1, 0, 1, 1]   # V5
]

# Координаты вершин (x, y)
x = [0, 4, 3, 1, -1]
y = [0, 0, 1, 1, 1]
labels = ['V1', 'V2', 'V3', 'V4', 'V5']



# Создаём окно для рисунка
plt.figure(figsize=(10, 8))

# Рисуем рёбра
n = len(adj_matrix)  # количество вершин
for i in range(n):
    for j in range(i + 1, n):  # только верхняя часть матрицы
        if adj_matrix[i][j] == 1:  # если есть ребро
            plt.plot([x[i], x[j]], [y[i], y[j]], 'gray', linewidth=2)

# Рисуем вершины
plt.scatter(x, y, c='lightblue', s=500, edgecolors='navy', linewidths=2)

# Подписываем вершины
for i in range(n):
    plt.text(x[i], y[i], labels[i], ha='center', va='center',
             fontsize=14, fontweight='bold', color='darkblue')

# Настройка внешнего вида
plt.title('Граф по матрице смежности', fontsize=16, fontweight='bold')
plt.xlabel('X')
plt.ylabel('Y')
plt.grid(True, alpha=0.3)
plt.axis('equal')  # одинаковый масштаб осей



# Добавляем текст с матрицами на рисунок
text = "Матрица смежности:\n"
for row in adj_matrix:
    text += str(row) + "\n"

text += "\nМатрица инцидентности:\n"
for row in inc_matrix:
    text += str(row) + "\n"

# Считаем количество рёбер
edge_count = sum(adj_matrix[i][j] for i in range(n) for j in range(i+1, n))
text += f"\nРёбер: {edge_count}"

# Размещаем текст на рисунке
plt.text(0.98, 0.98, text, transform=plt.gca().transAxes,
         fontsize=9, family='monospace', verticalalignment='top',
         horizontalalignment='right',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))



plt.savefig('graph.png', dpi=300, bbox_inches='tight')
print("Рисунок сохранён в graph.png")

plt.show()
print("Готово")