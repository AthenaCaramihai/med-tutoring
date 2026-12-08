from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class ContactLinksOut(BaseModel):
    """Forma răspunsului HTTP (camelCase în JSON)."""

    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    whatsapp_url: str
    sms_url: str
