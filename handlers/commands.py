from telegram import Update
from telegram.ext import ContextTypes
import aiohttp

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hey! I'm your personal assistant bot.\nUse /help to see commands.")

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cmds = "/weather <city> - Get weather\n/remind <minutes> <message> - Set reminder\n"
    await update.message.reply_text(f"Available commands:\n{cmds}")

async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /weather <city>"); return
    city = " ".join(context.args)
    async with aiohttp.ClientSession() as session:
        async with session.get(f"https://wttr.in/{city}?format=3") as resp:
            text = await resp.text()
            await update.message.reply_text(text)

async def remind(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 2:
        await update.message.reply_text("Usage: /remind <minutes> <message>"); return
    minutes = int(context.args[0])
    msg = " ".join(context.args[1:])
    await update.message.reply_text(f"Reminder set for {minutes} min: {msg}")
    context.job_queue.run_once(
        lambda ctx: ctx.bot.send_message(update.effective_chat.id, f"⏰ Reminder: {msg}"),
        when=minutes * 60
    )

