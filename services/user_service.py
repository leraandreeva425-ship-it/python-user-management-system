import hashlib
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
    if role not in ('Администратор', 'Пользователь'):
        return False, "Недопустимая роль"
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
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "UPDATE users SET login = %s, role = %s WHERE id = %s",
                    (login, role, user_id)
                )
                if cur.rowcount == 0:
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