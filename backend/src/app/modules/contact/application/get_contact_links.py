from dataclasses import dataclass

from app.modules.contact.domain.repository import ContactSettingsRepository


@dataclass(frozen=True, slots=True)
class ContactLinks:
    """Rezultatul cazului de utilizare: un DTO simplu, fără logică."""

    whatsapp_url: str
    sms_url: str


class GetContactLinks:
    """Caz de utilizare: dă-mi linkurile de contact pentru vizitatori."""

    def __init__(self, settings: ContactSettingsRepository) -> None:
        self._settings = settings

    async def __call__(self) -> ContactLinks:
        contact = await self._settings.get()
        return ContactLinks(
            whatsapp_url=contact.whatsapp_url(), sms_url=contact.sms_url()
        )
