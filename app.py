import tkinter as tk
from tkinter import ttk, messagebox

from config import MAX_SIZE_KB
from models import Photo


def add_photo():
    file = file_entry.get().strip()
    author = author_entry.get().strip()
    try:
        size = int(size_entry.get())
        if size <= 0:
            raise ValueError("өлшем 0-ден үлкен болуы керек")
        photo = Photo(file, size, author)
    except ValueError as error:
        messagebox.showerror("Қате", f"Деректерді тексеріңіз: {error}")
        return
    if size > MAX_SIZE_KB:
        messagebox.showwarning("Шектеу", f"Файл {MAX_SIZE_KB} КБ-тан үлкен, қосылмайды")
        return
    status = "Үлкен" if photo.is_large() else "Қалыпты"
    table.insert("", "end", values=(file, size, author, status))
    count_label.config(text=f"Фото саны: {len(table.get_children())}")
    for entry in (file_entry, size_entry, author_entry):
        entry.delete(0, "end")


def delete_photo():
    for item in table.selection():
        table.delete(item)
    count_label.config(text=f"Фото саны: {len(table.get_children())}")


root = tk.Tk()
root.title("Фото галерея")
root.geometry("640x420")

form = tk.Frame(root)
form.pack(pady=10)
entries = []
for row, text in enumerate(("Файл аты", "Өлшемі, КБ", "Авторы")):
    tk.Label(form, text=text).grid(row=row, column=0, sticky="w", padx=5, pady=3)
    entry = tk.Entry(form, width=30)
    entry.grid(row=row, column=1, pady=3)
    entries.append(entry)
file_entry, size_entry, author_entry = entries

buttons = tk.Frame(root)
buttons.pack()
tk.Button(buttons, text="Қосу", width=12, command=add_photo).pack(side="left", padx=5)
tk.Button(buttons, text="Жою", width=12, command=delete_photo).pack(side="left", padx=5)

columns = ("Файл", "Өлшемі, КБ", "Авторы", "Күйі")
table = ttk.Treeview(root, columns=columns, show="headings", height=8)
for column in columns:
    table.heading(column, text=column)
    table.column(column, width=145)
table.pack(padx=10, pady=10, fill="both", expand=True)

count_label = tk.Label(root, text="Фото саны: 0")
count_label.pack(pady=(0, 8))

root.mainloop()