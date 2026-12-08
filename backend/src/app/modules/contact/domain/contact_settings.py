from dataclasses import dataclass

from app.modules.contact.domain.value_objects import MessageTemplate, PhoneNumber


@dataclass(frozen=True, slots=True)
class ContactSettings:
    """Agregatul modulului: datele de contact ale profesorului (un singur exemplar pe site).

    Deocamdată e imutabil, pentru că nu se poate modifica din aplicație. Când profesorul va putea
    edita numărul și mesajul (FR-050), devine mutabil, primește metode de tip `change_phone(...)`
    și un id, iar regulile de validare rămân în value objects.
    """

    phone: PhoneNumber
    template: MessageTemplate

    def whatsapp_url(self) -> str:
        return f"https://wa.me/{self.phone.digits}?text={self.template.url_encoded()}"

    def sms_url(self) -> str:
        return f"sms:{self.phone.international}?body={self.template.url_encoded()}"
