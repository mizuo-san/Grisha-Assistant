from recognize.rec import record_and_recognize_audio
from response.init import list_tolking, tts_engine
import requests

API_URL = 'http://127.0.0.1:5002/check/'

while True:
    # Якщо API-сервер активний — слухаємо голос
    try:
        status = requests.get(API_URL, timeout=2)
    except requests.RequestException:
        continue

    if status.status_code == 200:
        voice_input = record_and_recognize_audio()
        print(voice_input)

        if voice_input == 'стоп':
            break

        for handler in list_tolking:
            for trigger in handler.request:
                if trigger in voice_input:
                    handler.response(voice_input)
                    break

    tts_engine.runAndWait()
