
import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from openai import OpenAI

TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_KEY)

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🙏 Добро пожаловать в «Благо во благо»!\n\n"
        "Я AI-помощник нашего сообщества. "
        "Напишите мне, чем я могу помочь."
    )

async def answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=update.message.text
        )
        await update.message.reply_text(response.output_text)
    except Exception:
        await update.message.reply_text(
            "Произошла ошибка. Попробуйте немного позже."
        )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, answer))
    app.run_polling()

if __name__ == "__main__":
    main()
