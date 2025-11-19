# Главный скрипт
from api_for_work import YandexDiskClient, DogAPI
from settings import setup_logging, load_config, save_results, checking_existence

import logging


def main():
    find_breed = input('Введите название породы на английском языке: ')
    setup_logging()
    logger = logging.getLogger(__name__)
    checking_existence(find_breed)

    try:
        config = load_config('hw_8/config.json')
        token_yd = config['token']
        base_folder = config['folder_hw8']
        dog_api = DogAPI()
        yandex_api = YandexDiskClient(token_yd)
        breeds = dog_api.get_all_breeds()
        results = []
        for breed, sub_breeds in breeds.items():
            if breed == find_breed:
            # Создание папки породы собаки
                breed_folder = f'{base_folder}/{breed}'
                yandex_api.create_folder(breed_folder)
                if sub_breeds:
                    for sub_breed in sub_breeds:
                        process_sub_breed(dog_api, yandex_api, breed, sub_breed, breed_folder, results)
                else:
                    process_breed(dog_api, yandex_api, breed, breed_folder, results)
        save_results(results, 'hw_8/results.json')
        logger.info('Программа выполнена успешно')
    except Exception as e:
        logger.error(f'Ошибка выполнениия main: {str(e)}', exc_info=True)
        raise

def process_breed(dog_api: DogAPI, yandex_api: YandexDiskClient, 
                 breed: str, breed_folder: str, results: list) -> None:
    """Обработка породы без подпород"""
    logger = logging.getLogger(__name__)
    try:
        image_url = dog_api.get_breed_image(breed)
        filename = image_url.split('/')[-1]
        yandex_path = f'{breed_folder}/{breed}_{filename}'
        yandex_api.upload_from_url(image_url, yandex_path)
        results.append({
            'breed': breed,
            'sub_breed': None,
            'image_url': image_url,
            'yandex_path': yandex_path
        })
        logger.info(f'Успешно выполнено process_breed. загружено на Я.Диск{breed}')
    except Exception as e:
        logger.error(f'Ошибка выполнения process_breed {breed}: {str(e)}')

def process_sub_breed(dog_api: DogAPI, yandex_api: YandexDiskClient,
                     breed: str, sub_breed: str, breed_folder: str, results: list) -> None:
    """Обработка подпород"""
    logger = logging.getLogger(__name__)
    try:
        image_url = dog_api.get_breed_image(breed, sub_breed)
        filename = image_url.split('/')[-1]
        yandex_path = f'{breed_folder}/{breed}_{sub_breed}_{filename}'
        yandex_api.upload_from_url(image_url, yandex_path)
        results.append({
            'breed': breed,
            'sub_breed': sub_breed,
            'image_url': image_url,
            'yandex_path': yandex_path
        })
        logger.info(f'Успешно выполнено process_sub_breed. загружено на Я.Диск {breed} {sub_breed}')
    except Exception as e:
        logger.error(f'Ошибка выполнения process_sub_breed {breed} {sub_breed}: {str(e)}')

    
if __name__ == '__main__':
    main()