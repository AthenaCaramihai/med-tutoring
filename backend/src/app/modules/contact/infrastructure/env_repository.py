from app.config import Settings
from app.modules.contact.domain.contact_settings import ContactSettings
from app.modules.contact.domain.value_objects import MessageTemplate, PhoneNumber


class EnvContactSettingsRepository:
    """Build contact domain settings from typed environment configuration."""

    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    async def get(self) -> ContactSettings:
        return ContactSettings(
            phone=PhoneNumber(self._settings.contact_phone),
            template=MessageTemplate(self._settings.contact_message),
        )
