from typing import Protocol

from app.modules.contact.domain.contact_settings import ContactSettings


class ContactSettingsRepository(Protocol):
    """Interfața (portul) prin care domeniul cere datele. Implementarea stă în infrastructure."""

    async def get(self) -> ContactSettings: ...
