"""AI provider integration (OpenAI-compatible API)."""

import json
import urllib.request
import urllib.error
from typing import Optional, AsyncGenerator
from .config import Config

class AIProvider:
    def __init__(self, config: Config):
        self.config = config
        self.conversation_history: dict[int, list] = {}
    
    def chat(self, message: str, user_id: int, system_prompt: Optional[str] = None) -> str:
        """Send message to AI and get response."""
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        
        self.conversation_history[user_id].append({"role": "user", "content": message})
        
        # Keep last 20 messages for context
        if len(self.conversation_history[user_id]) > 20:
            self.conversation_history[user_id] = self.conversation_history[user_id][-20:]
        
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.extend(self.conversation_history[user_id])
        
        try:
            response = self._call_api(messages)
            self.conversation_history[user_id].append({"role": "assistant", "content": response})
            return response
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def _call_api(self, messages: list) -> str:
        """Call OpenAI-compatible API."""
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.config.openai_api_key}"
        }
        payload = json.dumps({
            "model": self.config.openai_model,
            "messages": messages,
            "max_tokens": 2000,
            "temperature": 0.7
        }).encode()
        
        req = urllib.request.Request(
            f"{self.config.openai_api_base}/chat/completions",
            data=payload,
            headers=headers
        )
        
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read())
            return data["choices"][0]["message"]["content"].strip()
    
    def clear_history(self, user_id: int):
        """Clear conversation history for user."""
        self.conversation_history.pop(user_id, None)
    
    def generate_image(self, prompt: str) -> Optional[str]:
        """Generate image using DALL-E or compatible API."""
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.config.openai_api_key}"
        }
        payload = json.dumps({
            "model": self.config.image_provider,
            "prompt": prompt,
            "n": 1,
            "size": "1024x1024",
            "response_format": "url"
        }).encode()
        
        req = urllib.request.Request(
            f"{self.config.openai_api_base}/images/generations",
            data=payload,
            headers=headers
        )
        
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read())
            return data["data"][0]["url"]
    
    def summarize(self, text: str, max_words: int = 100) -> str:
        """Summarize text."""
        return self.chat(
            f"Summarize this in {max_words} words:\n\n{text}",
            user_id=0,
            system_prompt="You are a concise summarizer."
        )
