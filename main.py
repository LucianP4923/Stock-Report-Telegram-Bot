"""
Stock Report Telegram Bot - Main Entry Point
"""
import logging
import asyncio
from telegram.ext import Application
from config.settings import TELEGRAM_TOKEN, LOG_LEVEL, DEBUG
from src.bot import setup_handlers
from config.logging_config import setup_logging

# Setup logging
setup_logging(LOG_LEVEL)
logger = logging.getLogger(__name__)


async def main():
    """Start the Telegram bot"""
    logger.info("Starting Stock Report Telegram Bot...")
    
    # Create the Application
    application = Application.builder().token(TELEGRAM_TOKEN).build()
    
    # Setup all handlers
    setup_handlers(application)
    
    # Start the bot
    async with application:
        await application.start()
        logger.info("Bot started and listening for updates...")
        
        if DEBUG:
            logger.warning("Running in DEBUG mode")
        
        # Keep the bot running
        await application.run_polling()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Bot encountered an error: {e}", exc_info=True)
