"""
Main entry point for the Telegram bot application.
Initializes and runs the bot with proper logging and error handling.
"""

import logging
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

from config import TELEGRAM_TOKEN
from handlers import command_handlers, message_handlers
from middleware import logging_middleware

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def main():
    """Start the bot."""
    # Create the Application
    application = Application.builder().token(TELEGRAM_TOKEN).build()

    # Add middleware for logging
    application.middleware(logging_middleware.logging_middleware)

    # Register command handlers
    application.add_handler(CommandHandler("start", command_handlers.start))
    application.add_handler(CommandHandler("help", command_handlers.help_command))
    application.add_handler(CommandHandler("info", command_handlers.info))

    # Register message handlers
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handlers.handle_message))
    application.add_handler(MessageHandler(filters.Document.ALL, message_handlers.handle_document))

    # Error handler
    application.add_error_handler(error_handler)

    # Run the bot
    logger.info("Bot starting...")
    async with application:
        await application.start()
        logger.info("Bot is running. Press Ctrl+C to stop.")
        await application.updater.start_polling()


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors caused by updates."""
    logger.error("Exception while handling an update:", exc_info=context.error)


if __name__ == "__main__":
    asyncio.run(main())
