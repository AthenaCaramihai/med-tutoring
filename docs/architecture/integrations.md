# Integrations

Status: Draft.

| Integration | Type | Direction | Decision | Failure behavior |
|---|---|---|---|---|
| WhatsApp | Link (`wa.me`) | User's device opens the app | [0008](../decisions/0008-contact-via-deep-links.md) | Link still opens; no server dependency |
| SMS | Link (`sms:`) | User's device opens the app | [0008](../decisions/0008-contact-via-deep-links.md) | Same |
| Meeting service | Embedded Jitsi (self-hosted) | Backend signs room token; browser joins | [0007](../decisions/0007-jitsi-for-online-sessions.md) | Site works; room page shows a clear message |
| Object storage | S3 API (MinIO) | Backend reads and writes | [0006](../decisions/0006-s3-compatible-object-storage.md) | Document endpoints return 503; rest works |
| OCR (later) | Library or service (e.g. Tesseract) | Backend async job | Future ADR | Document stays usable without text |
| Email (later) | SMTP | Backend sends invitations | Future ADR | Admin can share credentials manually |

## Contact links

```
WhatsApp: https://wa.me/<number>?text=<url-encoded template>
SMS:      sms:<number>?body=<url-encoded template>
```

- Numbers in international format without `+` or spaces for `wa.me`.
- Templates are stored in `contact.contact_settings`, editable by the admin, with a placeholder for grade (for example `{grade}`) filled client-side.
- The SMS is sent **from the visitor's phone**; the site never sends messages.

## Meeting integration

```mermaid
sequenceDiagram
  participant S as Student browser
  participant API as Backend (sessions)
  participant J as Jitsi
  S->>API: POST /sessions/{id}/join
  API->>API: check student is addressed by the session
  API-->>S: room name + short-lived JWT
  S->>J: join room (iframe API with JWT)
  J-->>S: video, audio, chat, screen share
```

The backend is the only issuer of room tokens, so a student cannot enter a room they are not addressed to.

## Object storage

The backend talks to the storage through a **port** (`FileStorage`) with an S3 adapter, so MinIO can be replaced by any S3-compatible service without touching the domain.
