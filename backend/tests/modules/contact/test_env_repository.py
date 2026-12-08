import pytest

from app.config import Settings
from app.modules.contact.domain.errors import InvalidPhoneNumber
from app.modules.contact.infrastructure.env_repository import EnvContactSettingsRepository


async def test_builds_domain_objects_from_settings():
    repository = EnvContactSettingsRepository(
        Settings(contact_phone="40712345678", contact_message="Salut")
    )

    contact = await repository.get()

    assert contact.phone.digits == "40712345678"
    assert contact.template.text == "Salut"


async def test_invalid_settings_raise_domain_errors():
    repository = EnvContactSettingsRepository(
        Settings(contact_phone="+40 712 345 678", contact_message="Salut")
    )

    with pytest.raises(InvalidPhoneNumber):
        await repository.get()
