from app.config import Settings
from app.modules.contact.domain.contact_settings import ContactSettings
from app.modules.contact.domain.value_objects import MessageTemplate, PhoneNumber


class EnvContactSettingsRepository:
    """Citește datele de contact din variabilele de mediu și le transformă în obiecte de domeniu.

    Când contactul va fi editabil de profesor, scrii `SqlAlchemyContactSettingsRepository`
    cu aceeași metodă `get()` și schimbi o linie în bootstrap.py. Restul codului nu se modifică.
    """

    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    async def get(self) -> ContactSettings:
        return ContactSettings(
            phone=PhoneNumber(self._settings.contact_phone),
            template=MessageTemplate(self._settings.contact_message),
        )
