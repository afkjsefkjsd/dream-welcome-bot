from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters
)
import os

TOKEN = os.getenv("BOT_TOKEN")

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.new_chat_members:
        for user in update.message.new_chat_members:

            await update.message.reply_text(
                f"""
🚀 Welcome {user.first_name}!

Thanks for joining Dream. 

📖 Please read the rules and pinned messages.

🤝 Be respectful.

Enjoy your stay! lets make dreams come true 
"""
            )

app = Application.builder().token(TOKEN).build()

app.add_handler(
    MessageHandler(
        filters.StatusUpdate.NEW_CHAT_MEMBERS,
        welcome
    )
)

app.run_polling()