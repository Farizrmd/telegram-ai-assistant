# 🤖 Telegram AI Assistant Bot

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

> Self-hosted Telegram AI assistant with chat, image generation, summarization, inline queries, and conversation memory. Works with any OpenAI-compatible API.

## ✨ Features

- 💬 **AI Chat** — Natural conversation with memory
- 🖼 **Image Generation** — DALL-E / Stable Diffusion support
- 📝 **Summarization** — Summarize any text or message
- 🔍 **Inline Queries** — Use @bot in any chat
- 🧠 **Conversation Memory** — Remembers last 20 messages
- ⚡ **Rate Limiting** — Configurable per-user limits
- 🔐 **Admin Controls** — Restrict access, group whitelisting
- 🐳 **Docker Ready** — One-command deployment

## 📦 Quick Start

### 1. Create Bot
Message [@BotFather](https://t.me/BotFather) on Telegram:
```
/newbot
# Follow instructions, get your TOKEN
```

### 2. Get API Key
- [OpenAI](https://platform.openai.com/api-keys) — Paid, best quality
- [Ollama](https://ollama.ai) — Free, local, private
- Any OpenAI-compatible provider

### 3. Deploy

**Docker (Recommended):**
```bash
git clone https://github.com/Farizrmd/telegram-ai-assistant.git
cd telegram-ai-assistant

# Edit .env
cp .env.example .env
nano .env

# Start
docker compose up -d
```

**Manual:**
```bash
git clone https://github.com/Farizrmd/telegram-ai-assistant.git
cd telegram-ai-assistant
pip install -r requirements.txt

export TELEGRAM_TOKEN="your_token"
export OPENAI_API_KEY="your_key"
python main.py
```

## ⚙️ Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `TELEGRAM_TOKEN` | — | Bot token from @BotFather |
| `OPENAI_API_KEY` | — | API key |
| `OPENAI_API_BASE` | `https://api.openai.com/v1` | API base URL |
| `OPENAI_MODEL` | `gpt-4o-mini` | Model name |
| `ADMIN_IDS` | — | Comma-separated admin user IDs |
| `ALLOWED_GROUPS` | — | Comma-separated group IDs (empty = all) |
| `ENABLE_IMAGE_GEN` | `false` | Enable image generation |
| `IMAGE_PROVIDER` | `dall-e-3` | Image model |

## 🎯 Commands

| Command | Description |
|---------|-------------|
| `/start` | Welcome message |
| `/help` | Show help |
| `/image <prompt>` | Generate AI image |
| `/summarize <text>` | Summarize text |
| `/clear` | Clear conversation history |
| `/model <name>` | Switch AI model |
| `/status` | Bot status |

## 🔌 Using with Ollama (Free)

```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Pull a model
ollama pull llama3.2

# Set in .env
OPENAI_API_KEY=ollama
OPENAI_API_BASE=http://localhost:11434/v1
OPENAI_MODEL=llama3.2
```

## 🤝 Contributing

1. Fork → Branch → Commit → PR

## 📄 License

MIT License - see [LICENSE](LICENSE)
