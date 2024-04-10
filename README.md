# Telegram Bot

Personal Telegram assistant bot built with python-telegram-bot.

## Commands
- `/weather <city>` — Current weather
- `/remind <min> <msg>` — Set a reminder
- `/help` — List commands

## Stack
- Python 3.12
- python-telegram-bot 20.7
- aiohttp

```bash
pip install -r requirements.txt
echo "BOT_TOKEN=your_token" > .env
python bot/main.py
```
