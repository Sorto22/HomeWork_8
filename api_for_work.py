# Классы для работы с API
import requests
import json
import logging

class YandexDiskClient:
    """
    Базовый класс для работы с Яндекс.Диском.
    """
    
    def __init__(self, token: str):
        self.token = token
        self.base_url = 'https://cloud-api.yandex.net/v1/disk/resources'
        self.logger = logging.getLogger(__name__)
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'OAuth {self.token}',
            'Content-Type': 'application/json'
        })

    def create_folder(self, folder_name: str) -> bool:
        """Создание папки на Яндекс.Диске"""
        url = f"{self.base_url}"
        params = {'path': folder_name}
        try:
            response = self.session.put(url, params=params)
            if response.status_code == 409:
                self.logger.warning(f"Папка '{folder_name}' уже существует на Яндекс.Диске")
                return True
                        
            self.logger.info(f"Папка '{folder_name}' успешно создана на Яндекс.Диске")
            return True
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Ошибка при создании папки '{folder_name}': {e}")
            return False
        return result is not None
    
    def upload_from_url(self, url: str, folder_name: str) -> bool:
        """Закрузка картинок собак на Яндекс.Диск по воздуху"""
        params = {
            'url': url,
            'path': folder_name,
            'disable_redirects': True
        }
        response = self.session.post(f'{self.base_url}/upload', params=params)
        response.raise_for_status()
        return True
    
    

class DogAPI:
    dog_url = 'https://dog.ceo/api'

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.session = requests.Session()

    def get_all_breeds(self) -> dict:
        """Словарь всех пород с подпородами собак"""
        url = f'{self.dog_url}/breeds/list/all'
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()['message']

    def get_breed_image(self, breed: str, sub_breed: str | None = None) -> str:
        """Получение ссылки на собаки"""
        if sub_breed:
            url = f'{self.dog_url}/breed/{breed}/{sub_breed}/images/random'
        else:
            url = f'{self.dog_url}/breed/{breed}/images/random'
        
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()['message']

