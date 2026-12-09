from validation import validate_age, validate_login, validate_role
from user_service import add_user, find_user
from reports import filter_users_by_role, get_oldest_user
from utils import format_user

users = []

while True:
    print("\n1 — Добавить пользователя")
    print("2 — Показать пользователей")
    print("3 — Найти по логину")
    print("4 — Фильтр по роли")
    print("5 — Максимальный возраст")
    print("0 — Выход")
    choice = input("Выберите пункт: ").strip()

    if choice == "1":
        login = input("Логин: ").strip()
        role = input("Роль: ").strip()
        age_text = input("Возраст: ").strip()
        
        if not validate_login(login) or not validate_role(role) or not validate_age(age_text):
            print("Ошибка: проверьте логин, роль и возраст.")
        elif not add_user(users, login, role, int(age_text)):
            print("Пользователь с указанным логином уже существует.")
        else:
            print("Пользователь добавлен.")
            
    elif choice == "2":
        if not users:
            print("Список пользователей пуст.")
        else:
            for user in users:
                print(format_user(user))
                
    elif choice == "3":
        user = find_user(users, input("Логин для поиска: ").strip())
        print(format_user(user) if user else "Пользователь не найден.")
        
    elif choice == "4":
        role = input("Роль: ").strip()
        filtered = filter_users_by_role(users, role)
        if not filtered:
            print("Пользователи с указанной ролью не найдены.")
        else:
            for user in filtered:
                print(format_user(user))
                
    elif choice == "5":
        user = get_oldest_user(users)
        print(format_user(user) if user else "Список пользователей пуст.")
        
    elif choice == "0":
        print("Работа программы завершена.")
        break
    else:
        print("Предупреждение: выберите пункт меню от 0 до 5.")

