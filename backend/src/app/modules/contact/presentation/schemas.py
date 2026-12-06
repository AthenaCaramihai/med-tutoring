from pydantic import BaseModel


class ContactLinksOut(BaseModel):
    whatsapp_url: str
    sms_url: str
