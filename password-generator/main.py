import random

def generate_password(length=16):
    # Власні списки символів
    lowercase = 'abcdefghijklmnopqrstuvwxyz'
    uppercase = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    digits = '0123456789'
    specials = '!@#$%^&*()-_=+[]{}<>?/|~'

    # Об’єднуємо всі символи в один рядок
    all_chars = lowercase + uppercase + digits + specials

    # Генеруємо пароль
    password = ''.join(random.choice(all_chars) for _ in range(length))
    return password

# Приклад використання
print("Згенерований пароль:", generate_password())
