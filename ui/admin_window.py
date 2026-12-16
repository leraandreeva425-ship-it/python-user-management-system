import tkinter as tk
from tkinter import messagebox, ttk

from services.user_service import get_all_users, unblock_user
from ui.user_form import UserForm


class AdminWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Панель администратора")
        self.geometry("700x400")

        columns = ("id", "login", "role", "status", "errors")
        self.users_tree = ttk.Treeview(self, columns=columns, show="headings")
        self.users_tree.heading("id", text="ID")
        self.users_tree.heading("login", text="Логин")
        self.users_tree.heading("role", text="Роль")
        self.users_tree.heading("status", text="Статус")
        self.users_tree.heading("errors", text="Ошибки")
        for col in columns:
            self.users_tree.column(col, width=100)
        self.users_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=5)
        self.add_user_button = tk.Button(btn_frame, text="Добавить", command=self.on_add)
        self.add_user_button.pack(side=tk.LEFT, padx=5)
        self.edit_user_button = tk.Button(btn_frame, text="Изменить", command=self.on_edit)
        self.edit_user_button.pack(side=tk.LEFT, padx=5)
        self.unblock_button = tk.Button(btn_frame, text="Разблокировать", command=self.on_unblock)
        self.unblock_button.pack(side=tk.LEFT, padx=5)
        self.refresh_button = tk.Button(btn_frame, text="Обновить", command=self.refresh_users)
        self.refresh_button.pack(side=tk.LEFT, padx=5)

        self.refresh_users()

    def refresh_users(self):
        try:
            users = get_all_users()
            for row in self.users_tree.get_children():
                self.users_tree.delete(row)
            for user in users:
                status = "Заблокирован" if user["is_blocked"] else "Активен"
                self.users_tree.insert("", tk.END, values=(
                    user["id"], user["login"], user["role"], status, user["failed_attempts"]
                ))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить пользователей:\n{e}")

    def get_selected_user_id(self):
        selected = self.users_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите пользователя в таблице и повторите действие")
            return None
        return self.users_tree.item(selected[0])["values"][0]

    def on_add(self):
        form = UserForm(self, mode="create")
        self.wait_window(form)
        self.refresh_users()

    def on_edit(self):
        user_id = self.get_selected_user_id()
        if user_id is None:
            return
        selected = self.users_tree.item(self.users_tree.selection()[0])["values"]
        form = UserForm(self, mode="edit", user_data=selected)
        self.wait_window(form)
        self.refresh_users()

    def on_unblock(self):
        user_id = self.get_selected_user_id()
        if user_id is None:
            return
        success, message = unblock_user(user_id)
        if success:
            messagebox.showinfo("Успех", message)
            self.refresh_users()
        else:
            messagebox.showerror("Ошибка", message)