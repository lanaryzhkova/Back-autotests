import os

import requests


class BaseAPI:
    """Класс для базовых методов"""

    def __init__(self, base_url):
        self.headers = {"Content-Type": "application/json"}
        self.base_url = base_url
        self.session = requests.session()
        username = os.getenv("API_USERNAME")
        password = os.getenv("API_PASSWORD")
        self.session.auth = (username, password)

    def _send_request(self, method, endpoint, **kwargs) -> requests.Response:
        """Универсальный метод отправки запроса"""
        url = f"{self.base_url}{endpoint}"

        try:
            response = self.session.request(method, url, **kwargs)
            response.raise_for_status()
            return response

        except requests.exceptions.HTTPError as e:
            print(f"HTTP Error {e.response.status_code} - {e.response.text}")
            raise

    def get_request(self, endpoint: str, **kwargs) -> requests.Response:
        """Метод отправки GET-запроса"""
        return self._send_request("GET", endpoint, **kwargs)

    def post_request(self, endpoint: str, **kwargs) -> requests.Response:
        """Метод отправки POST-запроса"""
        return self._send_request("POST", endpoint, **kwargs)

    def patch_request(self, endpoint: str, **kwargs) -> requests.Response:
        """Метод отправки PATCH-запроса"""
        return self._send_request("PATCH", endpoint, **kwargs)

    def delete_request(self, endpoint: str, **kwargs) -> requests.Response:
        """Метод отправки DELETE-запроса"""
        return self._send_request("DELETE", endpoint, **kwargs)
