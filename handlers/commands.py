"""Bot command handlers."""

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from telegram.constants import ChatAction, ParseMode

async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command."""
    await update.message.reply_text(
        "🤖 *AI Assistant Bot*\n\n"
        "I can help you with:\n"
        "💬 Chat — Just send me a message\n"
        "🖼 /image — Generate images\n"
        "📝 /summarize — Summarize text\n"
        "🗑 /clear — Clear conversation history\n"
        "❓ /help — Show this message\n\n"
        "_Just send me any message to start chatting!_",
        parse_mode=ParseMode.MARKDOWN
    )

async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command."""
    help_text = """
🤖 *AI Assistant Commands*

*Chat:*
💬 Just send any message — I\'ll respond with AI

*Commands:*
/start — Welcome message
/help — Show this help
/image `<prompt>` — Generate an image
/summarize `<text>` — Summarize text or reply to a message
/clear — Clear your conversation history
/model — Show/switch AI model
/status — Bot status and stats

*Tips:*
• I remember our conversation context
• Reply to a message with /summarize to summarize it
• Use /image to generate AI images
• /clear resets our conversation

*Rate Limit:* 20 messages per minute
"""
    await update.message.reply_text(help_text, parse_mode=ParseMode.MARKDOWN)

async def cmd_clear(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Clear conversation history."""
    ai = context.bot_data.get("ai")
    if ai:
        ai.clear_history(update.effective_user.id)
    await update.message.reply_text("🗑 Conversation history cleared!")

async def cmd_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Generate image from prompt."""
    config = context.bot_data.get("config")
    ai = context.bot_data.get("ai")
    
    if not config or not config.enable_image_gen:
        await update.message.reply_text("❌ Image generation is not enabled.")
        return
    
    prompt = " ".join(context.args) if context.args else None
    if not prompt:
        # Check if replying to a message
        if update.message.reply_to_message:
            prompt = update.message.reply_to_message.text
        else:
            await update.message.reply_text("Usage: /image <prompt>")
            return
    
    await update.message.chat.send_action(ChatAction.UPLOAD_PHOTO)
    
    try:
        url = ai.generate_image(prompt)
        if url:
            await update.message.reply_photo(photo=url, caption=f"🖼 Generated: {prompt[:100]}")
        else:
            await update.message.reply_text("❌ Failed to generate image.")
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)[:200]}")

async def cmd_summarize(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Summarize text or replied message."""
    ai = context.bot_data.get("ai")
    
    text = " ".join(context.args) if context.args else None
    
    # If replying to a message
    if not text and update.message.reply_to_message:
        text = update.message.reply_to_message.text
    
    if not text:
        await update.message.reply_text("Usage: /summarize <text> or reply to a message")
        return
    
    await update.message.chat.send_action(ChatAction.TYPING)
    result = ai.summarize(text)
    await update.message.reply_text(f"📝 *Summary:*\n\n{result}", parse_mode=ParseMode.MARKDOWN)

async def cmd_model(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show or switch AI model."""
    config = context.bot_data.get("config")
    ai = context.bot_data.get("ai")
    
    if context.args:
        new_model = context.args[0]
        config.openai_model = new_model
        await update.message.reply_text(f"✅ Model switched to: `{new_model}`", parse_mode=ParseMode.MARKDOWN)
    else:
        await update.message.reply_text(
            f"🤖 Current model: `{config.openai_model}`\n"
            f"🔄 Switch: /model `<model-name>`",
            parse_mode=ParseMode.MARKDOWN
        )

async def cmd_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show bot status."""
    ai = context.bot_data.get("ai")
    limiter = context.bot_data.get("limiter")
    config = context.bot_data.get("config")
    
    remaining = limiter.remaining(update.effective_user.id) if limiter else "N/A"
    history_len = len(ai.conversation_history.get(update.effective_user.id, [])) if ai else 0
    
    status = f"""
📊 *Bot Status*

🤖 Model: `{config.openai_model}`
💬 Your messages in context: {history_len}
⚡ Remaining rate limit: {remaining}/min
🔗 API: `{config.openai_api_base}`
🎨 Image gen: {'✅' if config.enable_image_gen else '❌'}
"""
    await update.message.reply_text(status, parse_mode=ParseMode.MARKDOWN)
