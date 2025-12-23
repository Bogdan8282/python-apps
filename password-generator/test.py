import math

def estimate_crack_time(password):
    # Визначаємо кількість можливих символів
    char_set_size = 0

    # Ознаки присутності певних типів символів
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() for c in password)

    # Додаємо відповідну кількість символів
    if has_lower:
        char_set_size += 26
    if has_upper:
        char_set_size += 26
    if has_digit:
        char_set_size += 10
    if has_special:
        char_set_size += 32  # приблизна кількість спецсимволів

    # Кількість усіх можливих комбінацій
    combinations = char_set_size ** len(password)

    # Швидкість перебору (припустимо 1 мільярд/сек)
    guesses_per_second = 1_000_000_000

    # Час підбору у секундах
    seconds = combinations / guesses_per_second

    return seconds

def format_time(seconds):
    if seconds < 1:
        return "менше 1 секунди"
    minutes = seconds / 60
    hours = minutes / 60
    days = hours / 24
    years = days / 365
    if years >= 1:
        return f"{years:.2f} років"
    elif days >= 1:
        return f"{days:.2f} днів"
    elif hours >= 1:
        return f"{hours:.2f} годин"
    elif minutes >= 1:
        return f"{minutes:.2f} хвилин"
    else:
        return f"{seconds:.2f} секунд"

# Основна програма
user_password = input("Введіть свій пароль: ")
crack_time_seconds = estimate_crack_time(user_password)
readable_time = format_time(crack_time_seconds)

print(f"Оцінка часу підбору пароля: {readable_time}")
