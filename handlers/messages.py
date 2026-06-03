"""Message handlers for chat."""

from telegram import Update
from telegram.ext import ContextTypes
from telegram.constants import ChatAction

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle regular text messages — send to AI."""
    if not update.message or not update.message.text:
        return
    
    # Skip if in group and not mentioned (optional)
    if update.message.chat.type != "private":
        if not context.bot_data.get("config").allowed_groups:
            pass  # Allow all groups
        elif update.message.chat.id not in context.bot_data["config"].allowed_groups:
            return
    
    # Rate limiting
    limiter = context.bot_data.get("limiter")
    if limiter and not limiter.is_allowed(update.effective_user.id):
        remaining = limiter.remaining(update.effective_user.id)
        await update.message.reply_text(
            f"⚠️ Rate limit exceeded. Try again in a minute. ({remaining} remaining)"
        )
        return
    
    # Get AI response
    ai = context.bot_data.get("ai")
    if not ai:
        await update.message.reply_text("❌ AI provider not configured.")
        return
    
    # Show typing indicator
    await update.message.chat.send_action(ChatAction.TYPING)
    
    try:
        response = ai.chat(
            update.message.text,
            user_id=update.effective_user.id,
            system_prompt="You are a helpful, friendly AI assistant. Be concise but thorough."
        )
        
        # Split long messages
        if len(response) > 4096:
            for i in range(0, len(response), 4096):
                await update.message.reply_text(response[i:i+4096])
        else:
            await update.message.reply_text(response)
            
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)[:200]}")

async def handle_inline(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle inline queries."""
    from telegram import InlineQueryResultArticle, InputTextMessageContent
    
    query = update.inline_query.query
    if not query:
        return
    
    ai = context.bot_data.get("ai")
    if not ai:
        return
    
    try:
        response = ai.chat(query, user_id=update.effective_user.id)
        
        results = [
            InlineQueryResultArticle(
                id="ai_response",
                title="AI Response",
                description=response[:100],
                input_message_content=InputTextMessageContent(response)
            )
        ]
        
        await update.inline_query.answer(results, cache_time=300)
    except Exception:
        pass
