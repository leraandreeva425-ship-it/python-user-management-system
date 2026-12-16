from services.user_service import (
    get_user_by_login,
    register_failed_attempt,
    reset_failed_attempts,
    verify_password,
)

INVALID_MESSAGE = "Вы ввели неверный логин или пароль. Пожалуйста проверьте ещё раз введенные данные"
SUCCESS_MESSAGE = "Вы успешно авторизовались"
BLOCKED_MESSAGE = "Вы заблокированы. Обратитесь к администратору"

def authenticate_user(login, password, captcha_ok):
    login = login.strip()
    if not login or not password:
        return "VALIDATION_ERROR", None, "Заполните обязательные поля Логин и Пароль."
    user = get_user_by_login(login)
    if user is None:
        return "INVALID_CREDENTIALS", None, INVALID_MESSAGE
    if user["is_blocked"]:
        return "BLOCKED", None, BLOCKED_MESSAGE
    password_ok = verify_password(password, user["password_hash"])
    if not captcha_ok or not password_ok:
        state = register_failed_attempt(user["id"])
        if state["is_blocked"]:
            return "BLOCKED", None, BLOCKED_MESSAGE
        return "INVALID_CREDENTIALS", None, INVALID_MESSAGE
    reset_failed_attempts(user["id"])
    return "SUCCESS", user, SUCCESS_MESSAGE