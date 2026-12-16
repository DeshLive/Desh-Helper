import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    bot_token: str
    ai_api_key: str
    ai_api_url: str
    ai_model: str
    human_contact_url: str

    @classmethod
    def from_env(cls) -> "Settings":
        bot_token = os.getenv("BOT_TOKEN", "").strip()
        if not bot_token:
            raise RuntimeError("BOT_TOKEN is required")

        return cls(
            bot_token=bot_token,
            ai_api_key=os.getenv("AI_API_KEY", "").strip(),
            ai_api_url=os.getenv(
                "AI_API_URL",
                "https://api.openai.com/v1/chat/completions",
            ).strip(),
            ai_model=os.getenv("AI_MODEL", "gpt-4o-mini").strip(),
            human_contact_url=os.getenv("HUMAN_CONTACT_URL", "").strip(),
        )
