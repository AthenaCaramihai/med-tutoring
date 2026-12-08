from dataclasses import dataclass
from urllib.parse import quote

from app.modules.contact.domain.errors import InvalidMessageTemplate, InvalidPhoneNumber

MAX_TEMPLATE_LENGTH = 300


@dataclass(frozen=True, slots=True)
class PhoneNumber:
    """Număr în format internațional, doar cifre, fără "+" (ex: 40712345678)."""

    digits: str

    def __post_init__(self) -> None:
        if not (
            self.digits.isascii()
            and self.digits.isdigit()
            and 8 <= len(self.digits) <= 15
        ):
            raise InvalidPhoneNumber(
                "Numărul trebuie să aibă 8-15 cifre, fără + sau spații."
            )

    @property
    def international(self) -> str:
        return f"+{self.digits}"


@dataclass(frozen=True, slots=True)
class MessageTemplate:
    """Mesajul pe care vizitatorul îl vede deja scris când apasă WhatsApp sau SMS."""

    text: str

    def __post_init__(self) -> None:
        if not self.text.strip():
            raise InvalidMessageTemplate("Mesajul predefinit nu poate fi gol.")
        if len(self.text) > MAX_TEMPLATE_LENGTH:
            raise InvalidMessageTemplate(
                f"Mesajul predefinit are cel mult {MAX_TEMPLATE_LENGTH} de caractere."
            )

    def url_encoded(self) -> str:
        return quote(self.text, safe="")
