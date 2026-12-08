import pytest
from app.modules.contact.domain.errors import InvalidMessageTemplate, InvalidPhoneNumber
from app.modules.contact.domain.value_objects import (
    MAX_TEMPLATE_LENGTH,
    MessageTemplate,
    PhoneNumber,
)


def test_phone_number_keeps_digits_and_adds_plus_for_international_form():
    phone = PhoneNumber("40712345678")

    assert phone.digits == "40712345678"
    assert phone.international == "+40712345678"


@pytest.mark.parametrize(
    "value", ["", "+40712345678", "0712 345 678", "abc", "123", "1" * 16]
)
def test_phone_number_rejects_invalid_values(value):
    with pytest.raises(InvalidPhoneNumber):
        PhoneNumber(value)


def test_message_template_url_encodes_special_characters():
    template = MessageTemplate("Salut, vreau meditații")

    assert template.url_encoded() == "Salut%2C%20vreau%20medita%C8%9Bii"


@pytest.mark.parametrize("value", ["", "   ", "x" * (MAX_TEMPLATE_LENGTH + 1)])
def test_message_template_rejects_blank_or_too_long_text(value):
    with pytest.raises(InvalidMessageTemplate):
        MessageTemplate(value)
