import requests
import unittest
from unittest.mock import patch


class YandexDiskAPI:
    BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"

    def __init__(self, token):
        self.token = token
        self.headers = {"Authorization": f"OAuth {self.token}"}

    def create_folder(self, folder_name):
        url = self.BASE_URL
        params = {"path": f"/{folder_name}"}
        response = requests.put(url, headers=self.headers, params=params)
        return response


class TestYandexDiskAPI(unittest.TestCase):
    def setUp(self):
        self.api = YandexDiskAPI("your_oauth_token_here")
        self.folder_name = "test_folder"

    @patch("requests.put")
    def test_create_folder_success(self, mock_put):
        #Успешный успех
        mock_put.return_value.status_code = 201
        mock_put.return_value.json.return_value = {
            "href": f"/disk/{self.folder_name}",
            "method": "GET",
            "templated": False,
        }

        response = self.api.create_folder(self.folder_name)
        self.assertEqual(response.status_code, 201)
        self.assertIn("href", response.json())

    @patch("requests.put")
    def test_create_folder_already_exists(self, mock_put):
        #Ответ существует
        mock_put.return_value.status_code = 409
        mock_put.return_value.json.return_value = {
            "message": "Папка уже существует",
            "description": "Resource already exists",
        }

        response = self.api.create_folder(self.folder_name)
        self.assertEqual(response.status_code, 409)
        self.assertIn("Resource already exists", response.json()["description"])

    @patch("requests.put")
    def test_create_folder_unauthorized(self, mock_put):
        #Ошибка
        mock_put.return_value.status_code = 401
        mock_put.return_value.json.return_value = {
            "error": "Unauthorized",
            "message": "Invalid OAuth token",
        }

        response = self.api.create_folder(self.folder_name)
        self.assertEqual(response.status_code, 401)
        self.assertIn("Invalid OAuth token", response.json()["message"])

    @patch("requests.put")
    def test_create_folder_insufficient_storage(self, mock_put):
        #Место
        mock_put.return_value.status_code = 507
        mock_put.return_value.json.return_value = {
            "error": "Insufficient Storage",
            "message": "Not enough space on Disk",
        }

        response = self.api.create_folder(self.folder_name)
        self.assertEqual(response.status_code, 507)
        self.assertIn("Not enough space", response.json()["message"])

    @patch("requests.put")
    def test_create_folder_bad_request(self, mock_put):
        #Ошибка
        mock_put.return_value.status_code = 400
        mock_put.return_value.json.return_value = {
            "error": "Bad Request",
            "message": "Invalid parameters",
        }

        response = self.api.create_folder("")  # Пустое имя папки
        self.assertEqual(response.status_code, 400)
        self.assertIn("Invalid parameters", response.json()["message"])


if __name__ == "__main__":
    unittest.main()