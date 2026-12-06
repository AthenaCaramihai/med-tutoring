# backend/src/app/modules/contact/presentation/router.py
from typing import Annotated

from fastapi import APIRouter, Depends

from app.config import Settings, get_settings
from app.modules.contact.domain.contact_settings import ContactSettings
from app.modules.contact.presentation.schemas import ContactLinksOut

router = APIRouter()


@router.get(
    "",
    response_model=ContactLinksOut,
    summary="Linkuri WhatsApp și SMS cu mesaj predefinit",
)
def get_contact_links(
    settings: Annotated[Settings, Depends(get_settings)],
) -> ContactLinksOut:
    contact = ContactSettings(
        phone=settings.contact_phone, message=settings.contact_message
    )
    return ContactLinksOut(
        whatsapp_url=contact.whatsapp_url(), sms_url=contact.sms_url()
    )
