from services.user_service import (
    create_user,
    get_user_by_login,
    register_failed_attempt,
    unblock_user,
    update_user,
)


def test_create_user_success(test_db):
    success, _message = create_user("new_user", "Secret123", "Пользователь")
    assert success is True
    user = get_user_by_login("new_user")
    assert user is not None
    assert user["role"] == "Пользователь"

def test_duplicate_login(test_db):
    create_user("dup_user", "Secret123", "Пользователь")
    success, message = create_user("dup_user", "Secret456", "Пользователь")
    assert success is False
    assert "уже существует" in message

def test_update_user(test_db):
    create_user("upd_user", "Secret123", "Пользователь")
    user = get_user_by_login("upd_user")
    success, _message = update_user(user["id"], "upd_user_new", "Администратор")
    assert success is True
    updated = get_user_by_login("upd_user_new")
    assert updated["role"] == "Администратор"

def test_unblock_user(test_db):
    create_user("block_user", "Secret123", "Пользователь")
    user = get_user_by_login("block_user")
    register_failed_attempt(user["id"])
    register_failed_attempt(user["id"])
    register_failed_attempt(user["id"])
    blocked = get_user_by_login("block_user")
    assert blocked["is_blocked"] is True
    success, _message = unblock_user(user["id"])
    assert success is True
    unblocked = get_user_by_login("block_user")
    assert unblocked["is_blocked"] is False
    assert unblocked["failed_attempts"] == 0