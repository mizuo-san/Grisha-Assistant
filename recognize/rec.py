import speech_recognition

recognizer = speech_recognition.Recognizer()
microphone = speech_recognition.Microphone()


def record_and_recognize_audio(*args: tuple):
    """
    Запис та розпізнавання аудіо з мікрофона
    """
    with microphone:
        recognized_data = ''

        # Регулювання рівня фонового шуму
        recognizer.adjust_for_ambient_noise(microphone, duration=2)

        try:
            print('Слухаю...')
            audio = recognizer.listen(microphone, 5, 5)

        except speech_recognition.WaitTimeoutError:
            print('Мікрофон не відповідає. Перевірте підключення.')
            return ''

        # Розпізнавання через Google Speech API
        try:
            print('Розпізнаю...')
            recognized_data = recognizer.recognize_google(audio, language='uk-UA').lower()

        except speech_recognition.UnknownValueError:
            pass

        except speech_recognition.RequestError:
            print('Немає інтернет-з\'єднання. Перевірте мережу.')

        return recognized_data
