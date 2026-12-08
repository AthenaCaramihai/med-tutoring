from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Setări citite din variabilele de mediu (în Docker vin din .env)."""

    contact_phone: str  # internațional, doar cifre, fără "+" (ex: 40712345678)
    contact_message: str  # mesajul predefinit pentru WhatsApp și SMS


@lru_cache
def get_settings() -> Settings:
    return Settings()
