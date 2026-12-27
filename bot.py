import os
import lolka

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("Не задан BOT_TOKEN")

bot = lolka.Bot()

@bot.event
async def on_ready():
    print(f"Music-bot запущен: {bot.user}")

bot.run(TOKEN)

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
