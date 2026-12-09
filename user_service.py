def find_user(users, login):
    for user in users:
        if user["login"].lower() == login.lower():
            return user
    return None

def add_user(users, login, role, age):
    if find_user(users, login) is not None:
        return False
    users.append({"login": login, "role": role, "age": age})
    return True