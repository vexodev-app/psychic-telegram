"""
FIRE PRANKER Telegram Bot
------------------------
Install:
    pip install "python-telegram-bot>=21,<23"

Run:
    python fire_pranker_bot.py

The bot asks for your Telegram Bot Token when it starts.
You can also set TELEGRAM_BOT_TOKEN as an environment variable.
"""

import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_NAME = "FIRE PRANKER"
APP_DESCRIPTION = (
    "🔥 FIRE PRANKER\n\n"
    "Welcome! Use the button below to get the app."
)

# You can set this environment variable, or enter the link when the bot starts.
DEFAULT_DOWNLOAD_URL = os.getenv("https://github.com/vexodev-app/Fire-pranker-2.0/releases/download/Fire_pranker/FIRE.PRANKER.2.0_2.3.2.apk", "").strip()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "👋 Welcome to FIRE PRANKER Bot!\n\n"
        "Send /app to view app information and the download link."
    )


async def app(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    download_url = context.application.bot_data.get("download_url", "")
    message = APP_DESCRIPTION

    if download_url:
        message += f"\n\n📥 Download: {download_url}"
    else:
        message += (
            "\n\n⚠️ Download link is not configured yet. "
            "Set APP_DOWNLOAD_URL or enter it when the bot starts."
        )

    await update.message.reply_text(message, disable_web_page_preview=False)


def ask_value(prompt: str, default: str = "") -> str:
    value = input(prompt).strip()
    return value or default


def main() -> None:
    token = os.getenv("9037256075:AAHuCbDczdXZlKEQNetbQ3PsmfFVVrL1PsM", "").strip()
    if not token:
        token = ask_value("Enter your Telegram Bot Token: ")

    if not token:
        raise SystemExit("Error: Bot token is required.")

    download_url = DEFAULT_DOWNLOAD_URL
    if not download_url:
        download_url = ask_value("Enter app download URL (GitHub link): ")

    application = Application.builder().token(token).build()
    application.bot_data["download_url"] = download_url

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("app", app))

    print("FIRE PRANKER Bot is running. Press Ctrl+C to stop.")
    application.run_polling()


if __name__ == "__main__":
    main()
