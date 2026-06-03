#!/usr/bin/env python3
"""Telegram AI Assistant Bot — main entry point."""

import logging
from telegram.ext import (
    ApplicationBuilder, CommandHandler, MessageHandler, 
    InlineQueryHandler, filters
)

from bot.config import Config
from bot.ai import AIProvider
from bot.rate_limiter import RateLimiter
from handlers.commands import (
    cmd_start, cmd_help, cmd_clear, cmd_image,
    cmd_summarize, cmd_model, cmd_status
)
from handlers.messages import handle_message, handle_inline

# Logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def main():
    """Start the bot."""
    config = Config.from_env()
    
    if not config.telegram_token:
        print("❌ TELEGRAM_TOKEN not set!")
        print("   Get token from @BotFather")
        return
    
    if not config.openai_api_key:
        print("❌ OPENAI_API_KEY not set!")
        return
    
    # Initialize components
    ai = AIProvider(config)
    limiter = RateLimiter(max_requests=config.rate_limit_per_minute)
    
    # Build application
    app = ApplicationBuilder().token(config.telegram_token).build()
    
    # Store shared data
    app.bot_data["config"] = config
    app.bot_data["ai"] = ai
    app.bot_data["limiter"] = limiter
    
    # Command handlers
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("clear", cmd_clear))
    app.add_handler(CommandHandler("image", cmd_image))
    app.add_handler(CommandHandler("summarize", cmd_summarize))
    app.add_handler(CommandHandler("model", cmd_model))
    app.add_handler(CommandHandler("status", cmd_status))
    
    # Message handler (chat)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Inline handler
    app.add_handler(InlineQueryHandler(handle_inline))
    
    # Start
    logger.info("🤖 Bot starting...")
    print("✅ Bot is running! Press Ctrl+C to stop.")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
