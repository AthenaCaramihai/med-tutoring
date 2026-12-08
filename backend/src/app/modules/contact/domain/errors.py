class ContactError(Exception):
    """Baza tuturor erorilor din modulul contact."""


class InvalidPhoneNumber(ContactError):
    pass


class InvalidMessageTemplate(ContactError):
    pass
