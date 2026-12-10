from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters
)

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message.text

    await update.message.reply_text(message)

def create_bot(token):
    app = Application.builder().token(token).build()

    app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, echo)
)

    return app