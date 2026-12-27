
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("Не задан BOT_TOKEN")

print("Music-bot запущен!")

/play [название] — включить музыку
/pause — пауза
/resume — продолжить
/skip — следующая песня
/stop — остановить музыку
/queue — очередь песен
/volume [1-100] — громкость
/nowplaying — текущая песня
/leave — отключить бота
/help — список команд
/bot - название бота
