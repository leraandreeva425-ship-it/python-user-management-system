import tkinter as tk

class AdminWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Окно администратора")
        self.geometry("300x200")
        tk.Label(self, text="Вы вошли как Администратор", font=("Arial", 14)).pack(pady=50)