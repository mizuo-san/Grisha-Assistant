# Grisha Assistant

A Python voice assistant with a GUI, weather/news/currency lookups, and browser automation. Controlled via a local Flask API toggle.

## Architecture

```
Grisha-Assistant/
├── main.py              # Main loop — listens to voice and dispatches commands
├── start.py             # Entry point (starts API server + main loop)
├── api/
│   └── main.py          # Flask API — start/stop toggle (port 5002)
├── app/
│   └── main.py          # Tkinter GUI — microphone on/off button
├── recognize/
│   └── rec.py           # Speech recognition via Google Speech API
└── response/
    ├── main.py          # Shared TTS engine and Tolking class
    ├── init.py          # Imports all response modules
    ├── hello/           # Greeting responses
    ├── currency/        # Live currency rates via Monobank API
    ├── weather_and_news/# Weather (sinoptik.ua) and news scraping
    ├── browser/         # Google Search via Selenium
    └── controlos/       # OS-level controls (volume, apps)
```

## Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install ChromeDriver**  
   Download [ChromeDriver](https://chromedriver.chromium.org/downloads) matching your Chrome version and place it in the project root (it is excluded from git via `.gitignore`).

3. **Run**  
   Start the Flask API server in one terminal:
   ```bash
   python api/main.py
   ```
   Open the GUI in another:
   ```bash
   python app/main.py
   ```
   Then run the main voice loop:
   ```bash
   python main.py
   ```

## Підтримувані голосові команди (українська)

| Фраза | Дія |
|-------|-----|
| `яка погода в <місто>` | Поточна температура з sinoptik.ua |
| `який курс <валюта>` | Актуальний курс з Monobank API |
| `новини` | Останні заголовки з pravda.com.ua, TSN, UNIAN |
| `стоп` | Зупинити асистента |

## Stack

- Python 3.x
- [Flask](https://flask.palletsprojects.com/) — local REST API
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) + Google Speech API
- [pyttsx3](https://pypi.org/project/pyttsx3/) — text-to-speech
- [customtkinter](https://github.com/TomSchimansky/CustomTkinter) — GUI
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) — web scraping
- [Selenium](https://www.selenium.dev/) — browser automation
