from app.config import Settings, get_settings
from app.main import app


def test_contact_returns_whatsapp_and_sms_links(client):
    response = client.get("/api/v1/contact")

    assert response.status_code == 200
    assert response.json() == {
        "whatsappUrl": "https://wa.me/40712345678?text=Salut",
        "smsUrl": "sms:+40712345678?body=Salut",
    }


def test_misconfigured_contact_logs_reason_and_returns_503_without_internal_details(
    client, caplog
):
    app.dependency_overrides[get_settings] = lambda: Settings(
        contact_phone="nu-este-numar", contact_message="Salut"
    )

    response = client.get("/api/v1/contact")

    assert response.status_code == 503
    assert response.json() == {"detail": "Contactul nu este disponibil momentan."}
    assert "Contact settings are invalid (InvalidPhoneNumber)" in caplog.text
    assert "8-15 cifre" in caplog.text
