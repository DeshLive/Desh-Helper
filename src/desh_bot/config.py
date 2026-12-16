import os
from dataclasses import dataclass
from urllib.parse import urlsplit


@dataclass(frozen=True)
class Settings:
    bot_token: str
    ai_api_key: str
    ai_api_url: str
    ai_model: str
    human_contact_url: str
    website_url: str
    creator_telegram_id: int | None
    webapp_url: str
    supabase_url: str
    supabase_service_role_key: str

    @classmethod
    def from_env(cls) -> "Settings":
        bot_token = os.getenv("BOT_TOKEN", "").strip()
        if not bot_token:
            raise RuntimeError("BOT_TOKEN is required")

        creator_id_value = os.getenv("CREATOR_TELEGRAM_ID", "").strip()
        if creator_id_value and not creator_id_value.isdecimal():
            raise RuntimeError("CREATOR_TELEGRAM_ID must contain only digits")

        webapp_url = os.getenv("WEBAPP_URL", "").strip()
        if webapp_url:
            parsed_url = urlsplit(webapp_url)
            if parsed_url.scheme != "https" or not parsed_url.netloc:
                raise RuntimeError("WEBAPP_URL must be an HTTPS URL")

        supabase_url = os.getenv("SUPABASE_URL", "").strip().rstrip("/")
        supabase_service_role_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "").strip()
        if bool(supabase_url) != bool(supabase_service_role_key):
            raise RuntimeError(
                "SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY must be configured together"
            )
        if supabase_url:
            parsed_url = urlsplit(supabase_url)
            if parsed_url.scheme != "https" or not parsed_url.netloc:
                raise RuntimeError("SUPABASE_URL must be an HTTPS URL")

        return cls(
            bot_token=bot_token,
            ai_api_key=os.getenv("AI_API_KEY", "").strip(),
            ai_api_url=os.getenv(
                "AI_API_URL",
                "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
            ).strip(),
            ai_model=os.getenv("AI_MODEL", "models/gemini-3.5-flash-lite").strip(),
            human_contact_url=os.getenv(
                "HUMAN_CONTACT_URL",
                "https://t.me/desh_contact",
            ).strip(),
            website_url=os.getenv(
                "WEBSITE_URL",
                "https://desh-website.netlify.app",
            ).strip(),
            creator_telegram_id=int(creator_id_value) if creator_id_value else None,
            webapp_url=webapp_url,
            supabase_url=supabase_url,
            supabase_service_role_key=supabase_service_role_key,
        )
