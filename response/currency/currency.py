import requests
from response.main import *

CURRENCY_INDICES = {
    'долара': 0,
    'євро': 1,
    'польського злотого': 82,
    'фунта': 3,
    'франка': 5,
}


def currency(voice_input):
    try:
        result = requests.get('https://api.monobank.ua/bank/currency', timeout=5)
        result.raise_for_status()
        data = result.json()
    except Exception:
        tts_engine.say('Не вдалося отримати курс валют. Перевірте інтернет-з\'єднання.')
        return

    for name, idx in CURRENCY_INDICES.items():
        if name in voice_input:
            try:
                buy = data[idx]['rateBuy']
                sell = data[idx]['rateSell']
                cross = data[idx]['rateCross']
            except (IndexError, KeyError):
                tts_engine.say(f'Дані по валюті {name} недоступні.')
                return

            if sell == 0 and buy == 0:
                tts_engine.say(f'Курс {name}: {round(cross, 2)} грн (крос-курс).')
            else:
                tts_engine.say(f'Курс {name}: купівля {round(buy, 2)}, продаж {round(sell, 2)} грн.')
            return


list_tolking.append(Tolking(
    ['який курс'],
    currency
))
