from response.main import *
import random
import requests
from bs4 import BeautifulSoup


WEATHER_CITIES = {
    'днепр': 'https://ua.sinoptik.ua/погода-дніпро',
    'стокгольм': 'https://sinoptik.ua/погода-стокгольм',
    'луцк': 'https://sinoptik.ua/погода-луцк',
    'кривой-рог': 'https://sinoptik.ua/погода-кривой-рог',
    'житомир': 'https://sinoptik.ua/погода-житомир',
    'винниц': 'https://sinoptik.ua/погода-винница',
    'ровно': 'https://sinoptik.ua/погода-ровно',
    'львов': 'https://sinoptik.ua/погода-львов',
    'киев': 'https://sinoptik.ua/погода-киев',
    'запорожье': 'https://sinoptik.ua/погода-запорожье',
    'одесс': 'https://sinoptik.ua/погода-одесса',
    'харьков': 'https://sinoptik.ua/погода-харьков',
}


def get_weather(voice_input):
    for city_key, url in WEATHER_CITIES.items():
        if city_key in voice_input:
            try:
                result = requests.get(url, timeout=5)
                result.raise_for_status()
                soup = BeautifulSoup(result.text, 'html.parser')
                temp_min = soup.find('div', class_='min').find('span').text
                temp_max = soup.find('div', class_='max').find('span').text
            except Exception:
                tts_engine.say(f'Не вдалося отримати погоду для міста {city_key}')
                return

            answers = [
                f'Сьогодні в {city_key} погода така: мінімум {temp_min}, максимум {temp_max}.',
                f'Мінімальна температура в {city_key}: {temp_min}. Максимальна: {temp_max}.',
                f'Температура повітря в {city_key} коливається від {temp_min} до {temp_max}.',
                f'У місті {city_key} очікується від {temp_min} до {temp_max} градусів.',
            ]
            tts_engine.say(random.choice(answers))
            return


list_tolking.append(Tolking(
    ['яка погода', 'як погода'],
    get_weather
))
