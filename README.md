# Translation Bot

Telegram bot for translating text between Uzbek and English.

## Features

- Translate Uzbek ↔ English
- Inline keyboard for direction selection
- Anti-spam throttling
- FSM-based user state management

## Installation

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

## Configuration

Copy `.env.example` to `.env` and set your bot token:

```
BOT_TOKEN=your_bot_token_here
```

Get a token from [@BotFather](https://t.me/BotFather).

## Running

```bash
python main.py
```
