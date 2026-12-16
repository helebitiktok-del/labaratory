from decorators import unique  # Імпортуємо декоратор unique з файлу decorators

def get_numbers():  # Створюємо функцію для отримання чисел
    return [1, 2, 3, 2, 4, 1, 5, 3]  # Повертаємо список чисел із повторами

@unique  # Застосовуємо декоратор для видалення повторів
def show_numbers():  # Створюємо функцію show_numbers
    return get_numbers()  # Повертаємо список чисел

print("Початковий список:", get_numbers())  # Виводимо початковий список
print("Список без повторів:", show_numbers())  # Виводимо список без повторів
