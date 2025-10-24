# What the project does

This project is a Telegram bot that connects Telegram with Trello, allowing you to manage tasks on a Trello board directly from a Telegram group chat.  

The main functionalities of the bot are:

1. **Create new Trello cards**  
   - Command: `/addtask <task>`  
   - Adds a new task as a card to a specified Trello board list (e.g., "To Do").  
   - Example: `/addtask Buy milk` → creates a new Trello card named "Buy milk".

2. **Update or rename existing Trello cards**  
   - Command: `/update <old task> - <new task>`  
   - Finds a card by its current name and changes its title to the new name.  
   - Example: `/update Buy milk - Buy almond milk` → renames the card.

3. **Delete Trello cards**  
   - Command: `/delete <task>`  
   - Removes a card from the Trello board.  
   - Example: `/delete Buy almond milk` → deletes the card named "Buy almond milk".

4. **Help and instructions**  
   - Command: `/start`  
   - Sends a message listing all available commands and how to use them.  

The bot demonstrates:
- Integration with external APIs (Telegram Bot API and Trello API)  
- Automation of task management directly from chat  
- Basic event handling and error checking (e.g., missing board, invalid commands)  

## How to set it up (with placeholders for environment variables)

1. **Clone the repository**:

```bash
git clone https://github.com/mt26pr/telegram-trello-integration.git
cd telegram-trello-integration
```

2. **Create a .env file in the project root** (don't push):
   - BOT_TOKEN =your_telegram_bot_token_here (token of your Telegram bot)
   - TRELLO_API_KEY=your_trello_api_key_here (your Trello developer API key)
   - TRELLO_TOKEN=your_trello_token_here (your Trello developer token)
   - BOARD_NAME=your_board_name_here (the exact name of your Trello board)

3. **Create a .env.example file with placeholders (safe to push)**:
   - BOT_TOKEN=your_telegram_bot_token_here
   - TRELLO_API_KEY=your_trello_api_key_here
   - TRELLO_TOKEN=your_trello_token_here
   - BOARD_NAME=your_board_name_here

## How to run via Docker

1. **Build the Docker image**:
   - docker build -t telegram-trello-bot .
2. **Run the container using the .env file**:
   - docker run --env-file .env telegram-trello-bot

**The bot will start and connect to Telegram and Trello automatically.**

## How the code works

1. **Load environment variables**  
   - Loads `BOT_TOKEN`, `TRELLO_API_KEY`, `TRELLO_TOKEN`, and `BOARD_NAME` from `.env`.  
   - Stops with an error if required variables are missing.

2. **Connect to Trello**  
   - Uses `TrelloClient` to access your Trello board.  
   - `get_board()` returns the board object by name.

3. **Connect to Telegram**  
   - Uses `python-telegram-bot` to connect the bot.  
   - Command handlers are added for `/start`, `/addtask`, `/update`, `/delete`.

4. **Handle commands**
   - `/start` – shows help and available commands.  
   - `/addtask <task>` – adds a new Trello card.  
   - `/delete <task>` – deletes a card by name.  
   - `/update <old> - <new>` – renames a card.  

5. **Error handling**  
   - Checks for missing arguments, invalid formats, or missing Trello board.  
   - Sends clear messages to the user for mistakes.

6. **Bot polling**  
   - `app.run_polling()` keeps the bot running and listening for commands in real time.

---

**Summary:** The bot allows managing Trello tasks via Telegram commands, with proper error handling and real-time updates.

