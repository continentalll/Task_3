import requests
from config.api_config import BASE_URL


class ApiClient:

    def create_user(self, email: str, password: str, name: str) -> dict:
        response = requests.post(
            f"{BASE_URL}/api/auth/register",
            json={"email": email, "password": password, "name": name}
        )
        response.raise_for_status()
        return response.json()

    def delete_user(self, access_token: str) -> None:
        requests.delete(
            f"{BASE_URL}/api/auth/user",
            headers={"Authorization": access_token}
        )