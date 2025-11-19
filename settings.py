import json
import logging
import os
import requests
import sys

def setup_logging() -> None:
    """Настройки логгера"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler()
        ]
    )

def load_config(config_path: str) -> dict:
    """Загрузка токена из config.json"""
    with open(config_path, 'r') as f:
        return json.load(f)

def save_results(data: dict, filename: str) -> None:
    """Сохранение информации по каждой картинке в results.json"""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)
        
def checking_existence(breed: str) -> bool:
    """Проверка правильности написания / существования breed"""
    setup_logging()
    logger = logging.getLogger(__name__)
    url = f'https://dog.ceo/api/breed/{breed}/images/random'
    response = requests.get(url)
    results = []
    if response.status_code == 404:
        results.append({
            'breed': breed,
            'response.status_code': response.status_code
        })
        save_results(results, 'hw_8/results.json')
        logger.info('Порода не найдена, проверьте правильность написания')
        sys.exit(0)