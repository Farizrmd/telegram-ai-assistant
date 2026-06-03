"""Configuration for Telegram AI Assistant."""

import os
from pathlib import Path
from dataclasses import dataclass, field
from typing import List

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    """Bot configuration."""
    
    # Telegram
    telegram_token: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    
    # AI Provider
    ai_provider: str = os.getenv("AI_PROVIDER", "openai")
    
    # OpenAI
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    openai_base_url: str = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    
    # Anthropic
    anthropic_api_key: str = os.getenv("ANTHROPIC_API_KEY", "")
    anthropic_model: str = os.getenv("ANTHROPIC_MODEL", "claude-3-haiku-20240307")
    
    # Ollama
    ollama_url: str = os.getenv("OLLAMA_URL", "http://localhost:11434")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3")
    
    # Image generation
    image_provider: str = os.getenv("IMAGE_PROVIDER", "dall-e-3")
    
    # Admin
    admin_user_ids: List[int] = field(
        default_factory=lambda: [
            int(x) for x in os.getenv("ADMIN_USER_IDS", "").split(",") if x.strip()
        ]
    )
    
    # Settings
    max_message_length: int = int(os.getenv("MAX_MESSAGE_LENGTH", "4096"))
    render_mode: str = os.getenv("RENDER_MODE", "markdown")
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///data/bot.db")
    max_context_messages: int = int(os.getenv("MAX_CONTEXT_MESSAGES", "20"))
    
    # Paths
    data_dir: Path = Path("data")
    
    def __post_init__(self):
        self.data_dir.mkdir(parents=True, exist_ok=True)


config = Config()
