import requests
import uuid
from helpers.urls import API_URL


def generate_user():
    unique = str(uuid.uuid4())[:8]
    return {
        "email": f"autotest_{unique}@yandex.ru",
        "password": "Password123!",
        "name": f"AutoTest_{unique}",
    }


def create_user():
    """Создаёт пользователя через API и возвращает данные + токены."""
    user = generate_user()
    resp = requests.post(f"{API_URL}/auth/register", json=user)
    if resp.status_code != 200:
        raise Exception(f"Не удалось создать пользователя: {resp.text}")
    data = resp.json()
    user["access_token"] = data["accessToken"]
    user["refresh_token"] = data["refreshToken"]
    return user


def login_user(email, password):
    resp = requests.post(f"{API_URL}/auth/login", json={"email": email, "password": password})
    if resp.status_code != 200:
        raise Exception(f"Логин не удался: {resp.text}")
    return resp.json()


def delete_user(access_token):
    headers = {"Authorization": access_token}
    requests.delete(f"{API_URL}/auth/user", headers=headers)


def get_ingredients():
    resp = requests.get(f"{API_URL}/ingredients")
    return resp.json()["data"]
