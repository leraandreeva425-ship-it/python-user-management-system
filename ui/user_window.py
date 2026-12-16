import tkinter as tk


class UserWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Окно пользователя")
        self.geometry("300x200")
        tk.Label(self, text="Вы вошли как Пользователь", font=("Arial", 14)).pack(pady=50)