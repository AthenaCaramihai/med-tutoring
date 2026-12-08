"""Singurul loc din modul care cunoaște toate straturile: aici se leagă piesele."""

from typing import Annotated

from fastapi import Depends

from app.config import Settings, get_settings
from app.modules.contact.application.get_contact_links import GetContactLinks
from app.modules.contact.infrastructure.env_repository import (
    EnvContactSettingsRepository,
)
from app.modules.contact.presentation.router import build_router


def provide_get_contact_links(
    settings: Annotated[Settings, Depends(get_settings)],
) -> GetContactLinks:
    return GetContactLinks(EnvContactSettingsRepository(settings))


router = build_router(provide_get_contact_links)
