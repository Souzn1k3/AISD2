#Вычислить квадратный корень числа
#x с точностью до 6 знака после запятой. Не использовать библиотечные функции.

#третье задание за 5 баллов

x = 9.0

def calculate_square_root(x, tolerance=1e-6):
    """
    Вычисляет квадратный корень числа x с заданной точностью.

    Args:
        x (float): Число, квадратный корень которого нужно вычислить.
        tolerance (float): Точность вычисления.

    Returns:
        float: Квадратный корень числа x.
    """
    if x < 0:
        return None  # Нельзя вычислить квадратный корень из отрицательного числа

    guess = x  # Начальное приближение
    while True:
        next_guess = 0.5 * (guess + x / guess)  # Формула Ньютона для уточнения приближения
        if abs(guess - next_guess) < tolerance:  # Проверяем, достигнута ли заданная точность
            return next_guess
        guess = next_guess

# Пример использования
result = calculate_square_root(x)
print(result)