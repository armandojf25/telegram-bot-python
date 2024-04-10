from telegram import Update
from telegram.ext import ContextTypes

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if any(w in text.lower() for w in ["hello", "hi", "hey"]):
        await update.message.reply_text(f"Hey! 👋")
    else:
        await update.message.reply_text(f"You said: {text}")
