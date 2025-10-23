from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from trello import TrelloClient
import os

bot_token = os.environ.get("BOT_TOKEN", "placeholder")
trello_api_key = os.environ.get("TRELLO_API_KEY", "api_key")
trello_token = os.environ.get("TRELLO_TOKEN", "trello_token")




board_name = "trello1sttry"
board = None

client = TrelloClient(api_key=trello_api_key, token=trello_token)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hi, I am working")

async def addtask(update: Update, context: ContextTypes.DEFAULT_TYPE):
    task_text = " ".join(context.args)
    if not task_text:
        await update.message.reply_text(
            "Please write a task after the command, for example:\n/addtask Buy milk")
        return

    for b in client.list_boards():
        if b.name == board_name:
            board = b
            break

    todo_list = board.list_lists()[0]
    todo_list.add_card(task_text)
    await update.message.reply_text(f"✅ Task added to Trello: {task_text}")


if __name__ == "__main__":
    app = ApplicationBuilder().token(bot_token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("addtask", addtask))

    print("Bot is working!")
    app.run_polling()
