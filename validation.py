ALLOWED_ROLES = ("Администратор", "Пользователь")

def validate_login(login):
    login = login.strip()
    return bool(login) and len(login) >= 3

def validate_role(role):
    return role in ALLOWED_ROLES

def validate_age(age_text):
    return age_text.isdigit() and 0 < int(age_text) < 120