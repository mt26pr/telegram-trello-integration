from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

bot_token = "8314810333:AAFKjxodeFtXmqKrYeRjebGr1MFdx5VCmpo"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hi, I am working")

if __name__ == "__main__":
    app = ApplicationBuilder().token(bot_token).build()
    app.add_handler(CommandHandler("start", start))

    print("Bot is working!")
    app.run_polling()