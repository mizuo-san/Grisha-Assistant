from response.main import *
from bs4 import BeautifulSoup
import requests

NEWS_SOURCES = [
    ('https://www.pravda.com.ua/rus/news/', 'div', 'article_header'),
    ('https://tsn.ua/', 'div', 'l-sidebar__gap'),
    ('https://www.unian.ua/', 'a', 'main-unit__title'),
]


def fetch_news(url, tag, class_name):
    try:
        result = requests.get(url, timeout=5)
        result.raise_for_status()
        soup = BeautifulSoup(result.text, 'html.parser')
        element = soup.find(tag, class_=class_name)
        return element.text.strip() if element else 'Новину не знайдено.'
    except Exception:
        return f'Не вдалося отримати новини з {url}'


def news_response(voice_input):
    for url, tag, cls in NEWS_SOURCES:
        text = fetch_news(url, tag, cls)
        tts_engine.say(text)


list_tolking.append(Tolking(
    ['новини'],
    news_response
))
