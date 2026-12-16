from services.auth_service import authenticate_user
from services.user_service import create_user


def test_auth_success(test_db):
    create_user("auth_user", "Secret123", "Пользователь")
    status, user, _message = authenticate_user("auth_user", "Secret123", True)
    assert status == "SUCCESS"
    assert user["login"] == "auth_user"

def test_auth_wrong_password(test_db):
    create_user("auth_user2", "Secret123", "Пользователь")
    status, _user, _message = authenticate_user("auth_user2", "WrongPass", True)
    assert status == "INVALID_CREDENTIALS"

def test_auth_block_after_three_errors(test_db):
    create_user("auth_user3", "Secret123", "Пользователь")
    for _ in range(3):
        status, _user, _message = authenticate_user("auth_user3", "WrongPass", True)
    assert status == "BLOCKED"