from app.modules.contact.application.get_contact_links import ContactLinks, GetContactLinks
from app.modules.contact.domain.contact_settings import ContactSettings
from app.modules.contact.domain.value_objects import MessageTemplate, PhoneNumber


class InMemoryContactSettingsRepository:
    """Dublură de test: nu are nevoie de variabile de mediu, de bază de date sau de rețea."""

    def __init__(self, settings: ContactSettings) -> None:
        self._settings = settings

    async def get(self) -> ContactSettings:
        return self._settings


async def test_returns_whatsapp_and_sms_links():
    repository = InMemoryContactSettingsRepository(
        ContactSettings(phone=PhoneNumber("40712345678"), template=MessageTemplate("Salut"))
    )

    links = await GetContactLinks(repository)()

    assert links == ContactLinks(
        whatsapp_url="https://wa.me/40712345678?text=Salut",
        sms_url="sms:+40712345678?body=Salut",
    )
