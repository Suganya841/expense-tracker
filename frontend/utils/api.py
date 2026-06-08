import httpx

BASE_URL = "http://127.0.0.1:8000"

def login(username, password):
    response = httpx.post(
        f"{BASE_URL}/login",
        data={
            "username": username,
            "password": password
        }
    )
    return response.json()

def get_expenses(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = httpx.get(
        f"{BASE_URL}/expenses",
        headers=headers
    )

    return response.json()