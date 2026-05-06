def find_min_max(arr):
    """
    Функція знаходить мінімальний і максимальний елемент у списку
    методом "розділяй і володарюй".

    Повертає кортеж:
    (мінімум, максимум)
    """

    # Якщо список порожній — це помилка
    if len(arr) == 0:
        raise ValueError("Список не може бути порожнім")

    # Базовий випадок 1:
    # якщо у списку тільки один елемент - то він одночасно і мінімальний, і максимальний
    if len(arr) == 1:
        return arr[0], arr[0]

    # Базовий випадок 2:
    # якщо у списку два елементи - то ми можемо просто порівняти їх між собою і визначити, який з них мінімальний, а який максимальний
    
    if len(arr) == 2:
        if arr[0] < arr[1]:
            return arr[0], arr[1]
        else:
            return arr[1], arr[0]

    # Розділяємо список на дві частини
    middle = len(arr) // 2

    left_part = arr[:middle]
    right_part = arr[middle:]

    # Рекурсивно шукаємо мінімум і максимум у лівій частині
    left_min, left_max = find_min_max(left_part)

    # Рекурсивно шукаємо мінімум і максимум у правій частині
    right_min, right_max = find_min_max(right_part)

    # Об'єднуємо результат:
    # загальний мінімум — це менше з двох мінімумів
    # загальний максимум — це більше з двох максимумів
    overall_min = min(left_min, right_min)
    overall_max = max(left_max, right_max)

    return overall_min, overall_max


# Перевірка роботи функції
numbers = [7, 2, 9, 4, 1, 8, 3]

result = find_min_max(numbers)

print("Список чисел:", numbers)
print("Мінімум і максимум:", result)