<<<<<<< HEAD
APP_TITLE = "Система управления пользователями"
users = []

while True:
    print(f"\n{APP_TITLE}")
    print("1 — Добавить пользователя")
    print("2 — Показать всех пользователей")
    print("3 — Найти пользователя по логину")
    print("4 — Показать пользователей по роли")
    print("5 — Показать пользователя с максимальным возрастом")
    print("0 — Выход")
    menu_choice = input("Выберите пункт: ").strip()

    if menu_choice == "1":
        login = input("Введите логин: ").strip()
        role = input("Введите роль (Администратор/Пользователь): ").strip()
        age_text = input("Введите возраст: ").strip()

        if not login or not role or not age_text:
            print("Ошибка: все поля обязательны для заполнения.")
        elif role != "Администратор" and role != "Пользователь":
            print("Ошибка: допустимы роли 'Администратор' или 'Пользователь'.")
        elif not age_text.isdigit():
            print("Ошибка: возраст должен быть целым неотрицательным числом.")
        else:
            age = int(age_text)
            login_exists = False
            for user in users:
                if user[0] == login:
                    login_exists = True
                    break
            if login_exists:
                print("Пользователь с указанным логином уже существует.")
            else:
                users.append([login, role, age])
                print("Пользователь добавлен.")

    elif menu_choice == "2":
        if not users:
            print("Список пользователей пуст.")
        else:
            print("\nПользователи:")
            for number, user in enumerate(users, start=1):
                print(f"{number}. Логин: {user[0]}, роль: {user[1]}, возраст: {user[2]}")

    elif menu_choice == "3":
        search_login = input("Введите логин для поиска: ").strip()
        found_user = None
        for user in users:
            if user[0] == search_login:
                found_user = user
                break
        if found_user is None:
            print("Пользователь не найден.")
        else:
            print(f"Найден: {found_user[0]}, {found_user[1]}, возраст {found_user[2]}")

    elif menu_choice == "4":
        role_filter = input("Введите роль для фильтра: ").strip()
        filtered_users = []
        for user in users:
            if user[1] == role_filter:
                filtered_users.append(user)
        if not filtered_users:
            print("Пользователи с указанной ролью не найдены.")
        else:
            print("\nНайденные пользователи:")
            for user in filtered_users:
                print(f"{user[0]} — {user[1]} — {user[2]}")
=======
print("Система управления пользователями")

successful_checks = 0
error_checks = 0
total_age = 0

while True:
    print("\nГлавное меню")
    print("1 — Проверить данные пользователя")
    print("2 — Показать статистику сеанса")
    print("3 — Показать три учебные попытки")
    print("0 — Выход")

    menu_choice = input("Выберите пункт: ").strip()

    if menu_choice == "1":
        full_name = input("Введите ФИО: ").strip()
        login = input("Введите логин: ").strip()
        role = input("Введите роль (Администратор/Пользователь): ").strip()
        birth_year_text = input("Введите год рождения: ").strip()
        current_year_text = input("Введите текущий год: ").strip()

        if not full_name or not login or not role:
            print("Ошибка: ФИО, логин и роль обязательны для заполнения.")
            error_checks += 1
        elif not birth_year_text.isdigit() or not current_year_text.isdigit():
            print("Ошибка: год рождения и текущий год должны быть целыми числами.")
            error_checks += 1
        else:
            birth_year = int(birth_year_text)
            current_year = int(current_year_text)

            if role != "Администратор" and role != "Пользователь":
                print("Ошибка: допустимы роли 'Администратор' или 'Пользователь'.")
                error_checks += 1
            elif birth_year < 1900 or birth_year > current_year:
                print("Ошибка: проверьте корректность года рождения.")
                error_checks += 1
            else:
                user_age = current_year - birth_year
                successful_checks += 1
                total_age += user_age

                print("\nКарточка пользователя")
                print(f"ФИО: {full_name}")
                print(f"Логин: {login}")
                print(f"Роль: {role}")
                print(f"Возраст: {user_age}")

    elif menu_choice == "2":
        total_checks = successful_checks + error_checks
        print("\nСтатистика сеанса")
        print(f"Всего проверок: {total_checks}")
        print(f"Успешных: {successful_checks}")
        print(f"С ошибкой: {error_checks}")

        if successful_checks > 0:
            average_age = total_age / successful_checks
            print(f"Средний возраст успешных карточек: {average_age:.1f}")
        else:
            print("Средний возраст пока не вычисляется: нет успешных карточек.")

    elif menu_choice == "3":
        print("\nТри учебные попытки")
        for attempt_number in range(1, 4):
            print(f"Попытка №{attempt_number}")

    elif menu_choice == "0":
        print("Работа программы завершена.")
        break
>>>>>>> 6ec29c25fa591cb82e7309eed2505bd6a7bb2435

    elif menu_choice == "5":
        if not users:
            print("Список пользователей пуст.")
        else:
            oldest_user = users[0]
            for user in users[1:]:
                if user[2] > oldest_user[2]:
                    oldest_user = user
            print(f"Максимальный возраст: {oldest_user[0]}, {oldest_user[1]}, {oldest_user[2]}")

    elif menu_choice == "0":
        print("Работа программы завершена.")
        break
    else:
<<<<<<< HEAD
        print("Ошибка: выберите пункт от 0 до 5.")
=======
        print("Ошибка: выберите пункт 0, 1, 2 или 3.")
>>>>>>> 6ec29c25fa591cb82e7309eed2505bd6a7bb2435
