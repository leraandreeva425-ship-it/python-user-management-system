import tkinter as tk
from tkinter import messagebox, ttk

from services.user_service import create_user, update_user


class UserForm(tk.Toplevel):
    def __init__(self, master, mode="create", user_data=None):
        super().__init__(master)
        self.title("Добавление" if mode == "create" else "Изменение")
        self.mode = mode
        self.user_data = user_data

        tk.Label(self, text="Логин").pack()
        self.login_entry = tk.Entry(self)
        self.login_entry.pack()
        if user_data:
            self.login_entry.insert(0, user_data[1])

        if mode == "create":
            tk.Label(self, text="Пароль").pack()
            self.password_entry = tk.Entry(self, show="*")
            self.password_entry.pack()

        tk.Label(self, text="Роль").pack()
        self.role_combobox = ttk.Combobox(self, values=("Администратор", "Пользователь"))
        self.role_combobox.pack()
        if user_data:
            self.role_combobox.set(user_data[2])

        self.save_button = tk.Button(self, text="Сохранить", command=self.on_save)
        self.save_button.pack(pady=5)
        self.cancel_button = tk.Button(self, text="Отмена", command=self.destroy)
        self.cancel_button.pack()

    def on_save(self):
        login = self.login_entry.get().strip()
        role = self.role_combobox.get().strip()
        if self.mode == "create":
            password = self.password_entry.get()
            if not login or not password or not role:
                messagebox.showwarning("Ошибка", "Заполните все обязательные поля")
                return
            success, message = create_user(login, password, role)
        else:
            if not login or not role:
                messagebox.showwarning("Ошибка", "Заполните все обязательные поля")
                return
            success, message = update_user(self.user_data[0], login, role)

        if success:
            messagebox.showinfo("Успех", message)
            self.destroy()
        else:
            messagebox.showerror("Ошибка", message)