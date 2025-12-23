import tkinter as tk
from tkinter import messagebox

# Функція для обчислення результату
def calculate():
    try:
        result = eval(entry.get())  # Виконує математичний вираз
        label_result.config(text=f"Результат: {result}")
    except Exception as e:
        messagebox.showerror("Помилка", f"Некоректний вираз!\n{e}")

# Функція для очищення поля вводу
def clear():
    entry.delete(0, tk.END)
    label_result.config(text="Результат: ")

# Створення головного вікна
window = tk.Tk()
window.title("Калькулятор")
window.geometry("300x200")

# Поле вводу
entry = tk.Entry(window, font=("Arial", 14))
entry.pack(pady=10)

# Кнопки
btn_frame = tk.Frame(window)
btn_frame.pack(pady=5)

btn_calc = tk.Button(btn_frame, text="Обчислити", command=calculate)
btn_calc.grid(row=0, column=0, padx=5)

btn_clear = tk.Button(btn_frame, text="Очистити", command=clear)
btn_clear.grid(row=0, column=1, padx=5)

# Поле результату
label_result = tk.Label(window, text="Результат: ", font=("Arial", 12))
label_result.pack(pady=10)

# Запуск головного циклу
window.mainloop()
