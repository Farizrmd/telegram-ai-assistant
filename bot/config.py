import os
from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Config:
    """Bot configuration from environment variables."""
    telegram_token: str = ""
    openai_api_key: str = ""
    openai_api_base: str = "https://api.openai.com/v1"
    openai_model: str = "gpt-4o-mini"
    admin_ids: list = field(default_factory=list)
    max_message_length: int = 4096
    rate_limit_per_minute: int = 20
    allowed_groups: list = field(default_factory=list)
    enable_image_gen: bool = False
    image_provider: str = "dall-e-3"
    
    @classmethod
    def from_env(cls):
        admin_ids_str = os.environ.get("ADMIN_IDS", "")
        admin_ids = [int(x.strip()) for x in admin_ids_str.split(",") if x.strip()]
        
        allowed_str = os.environ.get("ALLOWED_GROUPS", "")
        allowed = [int(x.strip()) for x in allowed_str.split(",") if x.strip()]
        
        return cls(
            telegram_token=os.environ.get("TELEGRAM_TOKEN", ""),
            openai_api_key=os.environ.get("OPENAI_API_KEY", ""),
            openai_api_base=os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1"),
            openai_model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
            admin_ids=admin_ids,
            allowed_groups=allowed,
            enable_image_gen=os.environ.get("ENABLE_IMAGE_GEN", "false").lower() == "true",
            image_provider=os.environ.get("IMAGE_PROVIDER", "dall-e-3"),
        )
