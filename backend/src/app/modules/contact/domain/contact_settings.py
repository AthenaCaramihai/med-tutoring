# backend/src/app/modules/contact/domain/contact_settings.py
from dataclasses import dataclass
from urllib.parse import quote


class InvalidContactSettings(ValueError):
    pass


@dataclass(frozen=True, slots=True)
class ContactSettings:
    """Numărul profesorului și mesajul predefinit. Aici trăiesc regulile pentru linkuri."""

    phone: str  # internațional, doar cifre, fără "+"
    message: str

    def __post_init__(self) -> None:
        if not (
            self.phone.isascii() and self.phone.isdigit() and 8 <= len(self.phone) <= 15
        ):
            raise InvalidContactSettings(
                "Numărul trebuie să aibă 8-15 cifre, fără + sau spații."
            )
        if not self.message.strip():
            raise InvalidContactSettings("Mesajul predefinit nu poate fi gol.")

    def whatsapp_url(self) -> str:
        return f"https://wa.me/{self.phone}?text={quote(self.message, safe='')}"

    def sms_url(self) -> str:
        return f"sms:+{self.phone}?body={quote(self.message, safe='')}"
