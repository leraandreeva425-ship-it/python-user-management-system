import tkinter as tk
from tkinter import messagebox

from services.auth_service import authenticate_user
from ui.captcha_widget import CaptchaWidget


class LoginWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Авторизация")
        self.geometry("450x550")
        
        tk.Label(self, text="АВТОРИЗАЦИЯ", font=("Arial", 16)).pack(pady=10)

        tk.Label(self, text="Логин").pack()
        self.login_entry = tk.Entry(self)
        self.login_entry.pack()

        tk.Label(self, text="Пароль").pack()
        self.password_entry = tk.Entry(self, show="*")
        self.password_entry.pack()

        self.captcha_puzzle = CaptchaWidget(self, "assets/captcha.jpg")
        self.captcha_puzzle.pack(pady=10)

        tk.Button(self, text="ВОЙТИ", command=self.on_login).pack(pady=10)
        tk.Button(self, text="Обновить CAPTCHA", command=self.captcha_puzzle.reset).pack()

    def on_login(self):
        login = self.login_entry.get().strip()
        password = self.password_entry.get()
        captcha_ok = self.captcha_puzzle.is_solved()
        
        try:
            status, user, message = authenticate_user(login, password, captcha_ok)
        except Exception as e:
            messagebox.showerror("Ошибка подключения", f"Не удалось подключиться к базе данных:\n{e}")
            return
        
        if status == "VALIDATION_ERROR":
            messagebox.showwarning("Ошибка", message)
        elif status == "SUCCESS":
            messagebox.showinfo("Успех", message)
            self.destroy()
            if user["role"] == "Администратор":
                from ui.admin_window import AdminWindow
                AdminWindow().mainloop()
            else:
                from ui.user_window import UserWindow
                UserWindow().mainloop()
        else:
            messagebox.showerror("Ошибка", message)