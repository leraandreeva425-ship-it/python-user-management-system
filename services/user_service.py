import hashlib
import hmac
import os

import psycopg

from database.database import get_connection


def hash_password(password):
    # 1. Генерируем случайную "соль" (16 случайных байт) и переводим в hex
    salt = os.urandom(16).hex()

    # 2. Хешируем пароль с солью 100 000 раз (алгоритм pbkdf2_hmac)
    pwd_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        bytes.fromhex(salt),
        100000
    ).hex()

    # 3. Возвращаем строку вида "соль$хеш"
    return f"{salt}${pwd_hash}"


def get_user_by_login(login):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, login, password_hash, role, is_blocked, failed_attempts FROM users WHERE login = %s",
                (login,)
            )
            return cur.fetchone()


def create_user(login, password, role):
    login = login.strip()
    if not login or not password or not role:
        return False, "Заполните все обязательные поля"
    if role not in ("Администратор", "Пользователь"):
        return False, "Недопустимая роль"
    if get_user_by_login(login) is not None:
        return False, "Пользователь с указанным логином уже существует"
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                pwd_hash = hash_password(password)
                cur.execute(
                    "INSERT INTO users (login, password_hash, role) VALUES (%s, %s, %s)",
                    (login, pwd_hash, role)
                )
                return True, "Пользователь создан"
    except psycopg.errors.UniqueViolation:
        return False, "Пользователь с таким логином уже существует"
    except Exception as e:
        return False, f"Ошибка: {e}"


def get_all_users():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, login, role, is_blocked, failed_attempts FROM users ORDER BY id")
            return cur.fetchall()


def update_user(user_id, login, role):
    login = login.strip()
    if not login or not role:
        return False, "Заполните все обязательные поля"
    if role not in ("Администратор", "Пользователь"):
        return False, "Недопустимая роль"
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "UPDATE users SET login = %s, role = %s WHERE id = %s RETURNING id, login, role",
                    (login, role, user_id)
                )
                result = cur.fetchone()
                if result is None:
                    return False, "Пользователь не найден"
                return True, "Данные обновлены"
    except psycopg.errors.UniqueViolation:
        return False, "Пользователь с таким логином уже существует"
    except Exception as e:
        return False, f"Ошибка: {e}"


def set_block_state(user_id, is_blocked, failed_attempts):
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "UPDATE users SET is_blocked = %s, failed_attempts = %s WHERE id = %s",
                    (is_blocked, failed_attempts, user_id)
                )
                if cur.rowcount == 0:
                    return False, "Пользователь не найден"
                return True, "Статус обновлён"
    except Exception as e:
        return False, f"Ошибка: {e}"


def verify_password(password, stored_hash):
    try:
        salt_hex, digest_hex = stored_hash.split("$", 1)
        digest = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            bytes.fromhex(salt_hex),
            100_000,
        )
        return hmac.compare_digest(digest.hex(), digest_hex)
    except (ValueError, TypeError):
        return False


def register_failed_attempt(user_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                UPDATE users
                SET failed_attempts = LEAST(failed_attempts + 1, 3),
                    is_blocked = (failed_attempts + 1 >= 3)
                WHERE id = %s
                RETURNING failed_attempts, is_blocked;
                """,
                (user_id,)
            )
            return cur.fetchone()


def reset_failed_attempts(user_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("UPDATE users SET failed_attempts = 0 WHERE id = %s", (user_id,))


def unblock_user(user_id):
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "UPDATE users SET is_blocked = FALSE, failed_attempts = 0 WHERE id = %s RETURNING id, login, is_blocked, failed_attempts",
                    (user_id,)
                )
                result = cur.fetchone()
                if result is None:
                    return False, "Пользователь не найден"
                return True, "Пользователь разблокирован"
    except Exception as e:
        return False, f"Ошибка: {e}"