from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from trello import TrelloClient
from dotenv import load_dotenv
import os

load_dotenv()

bot_token = os.getenv("BOT_TOKEN")
trello_api_key = os.getenv("TRELLO_API_KEY")
trello_token = os.getenv("TRELLO_TOKEN")
board_name = os.getenv("BOARD_NAME", "trello1sttry")

if not all([bot_token, trello_api_key, trello_token]):
    raise ValueError("Error: BOT_TOKEN, TRELLO_API_KEY, and TRELLO_TOKEN must be set in .env")

client = TrelloClient(api_key=trello_api_key, token=trello_token)

def get_board():
    for board in client.list_boards():
        if board.name == board_name:
            return board
    return None

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello! I am your Trello bot.\n"
        "Available commands:\n"
        "/addtask <task> — add a new task\n"
        "/update <old task> - <new name> — rename a task\n"
        "/delete <task> — delete a task")

async def addtask(update: Update, context: ContextTypes.DEFAULT_TYPE):
    task_text = " ".join(context.args)
    if not task_text:
        await update.message.reply_text(
            "Please write a task after the command, for example:\n/addtask Buy milk")
        return

    board = get_board()
    if not board:
        await update.message.reply_text("Board not found!")
        return

    todo_list = board.list_lists()[0]
    todo_list.add_card(task_text)
    await update.message.reply_text(f"Task added to Trello: {task_text}")

async def delete(update: Update, context: ContextTypes.DEFAULT_TYPE):
    task_text = " ".join(context.args)
    if not task_text:
        await update.message.reply_text("Usage: /delete <task name>")
        return

    board = get_board()
    if not board:
        await update.message.reply_text("Board not found!")
        return

    for lst in board.list_lists():
        for card in lst.list_cards():
            if card.name.lower() == task_text.lower():
                card.delete()
                await update.message.reply_text(f"Task deleted: {task_text}")
                return

    await update.message.reply_text(f"Task not found: {task_text}")

async def update_task(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = " ".join(context.args)
    if "-" not in text:
        await update.message.reply_text(
            "Usage format:\n/update <old name> - <new name>")
        return

    old_name, new_name = [part.strip() for part in text.split("-", 1)]

    board = get_board()
    if not board:
        await update.message.reply_text("Board not found!")
        return

    for lst in board.list_lists():
        for card in lst.list_cards():
            if card.name.lower() == old_name.lower():
                card.set_name(new_name)
                await update.message.reply_text(f"Renamed:\n{old_name} → {new_name}")
                return

    await update.message.reply_text(f"Task not found: {old_name}")

if __name__ == "__main__":
    app = ApplicationBuilder().token(bot_token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("addtask", addtask))
    app.add_handler(CommandHandler("delete", delete))
    app.add_handler(CommandHandler("update", update_task))

    print("Bot is working!")
    app.run_polling()
