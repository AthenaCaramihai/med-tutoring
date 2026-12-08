from app.modules.contact.domain.contact_settings import ContactSettings
from app.modules.contact.domain.value_objects import MessageTemplate, PhoneNumber


def make_settings(message: str = "Salut") -> ContactSettings:
    return ContactSettings(phone=PhoneNumber("40712345678"), template=MessageTemplate(message))


def test_whatsapp_url_has_number_without_plus_and_encoded_message():
    assert make_settings("Salut, vreau meditații").whatsapp_url() == (
        "https://wa.me/40712345678?text=Salut%2C%20vreau%20medita%C8%9Bii"
    )


def test_sms_url_has_number_with_plus():
    assert make_settings().sms_url() == "sms:+40712345678?body=Salut"
