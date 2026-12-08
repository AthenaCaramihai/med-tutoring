import logging
from collections.abc import Callable
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from app.modules.contact.application.get_contact_links import GetContactLinks
from app.modules.contact.domain.errors import ContactError
from app.modules.contact.presentation.schemas import ContactLinksOut

logger = logging.getLogger(__name__)


def build_router(get_contact_links: Callable[..., GetContactLinks]) -> APIRouter:
    """Primește furnizorul cazului de utilizare ca parametru, deci nu importă infrastructure."""
    router = APIRouter(prefix="/contact", tags=["contact"])

    @router.get(
        "",
        response_model=ContactLinksOut,
        summary="Linkuri WhatsApp și SMS cu mesaj predefinit",
    )
    async def read_contact_links(
        use_case: Annotated[GetContactLinks, Depends(get_contact_links)],
    ) -> ContactLinksOut:
        try:
            links = await use_case()
        except ContactError:
            # Configurare greșită (număr sau mesaj invalid): vizitatorul nu primește detalii interne.
            logger.exception("Datele de contact sunt configurate greșit")
            raise HTTPException(
                status_code=503, detail="Contactul nu este disponibil momentan."
            )
        return ContactLinksOut(whatsapp_url=links.whatsapp_url, sms_url=links.sms_url)

    return router
