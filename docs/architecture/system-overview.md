# System overview

Status: Draft. Follows the **C4 model** at two levels (context and containers); component level is in [backend-architecture](backend-architecture.md).

## Context (level 1)

Who uses the system and what it talks to.

```mermaid
flowchart LR
  guest([Guest])
  student([Student])
  admin([Admin / Tutor])

  subgraph sys[med-tutoring]
    app[Web application]
  end

  wa[[WhatsApp app]]
  sms[[SMS app]]
  meet[[Meeting service<br/>Jitsi or LiveKit]]

  guest -->|reads public site| app
  student -->|documents, sessions, reviews| app
  admin -->|manages documents, students, sessions| app
  app -->|wa.me link| wa
  app -->|sms: link| sms
  app -->|embedded room| meet
```

WhatsApp and SMS are **links that open the user's own apps**; there is no server-side integration.

## Containers (level 2)

```mermaid
flowchart TB
  browser([Browser])

  subgraph docker[Docker Compose]
    nginx[nginx<br/>reverse proxy + static files]
    fe[Angular SPA<br/>static build served by nginx]
    api[FastAPI backend<br/>modular monolith]
    db[(PostgreSQL)]
    s3[(MinIO<br/>S3-compatible storage)]
    jitsi[Jitsi Meet<br/>video rooms]
  end

  browser -->|HTTPS| nginx
  nginx -->|/| fe
  nginx -->|/api/v1| api
  nginx -->|/meet| jitsi
  api -->|SQL| db
  api -->|S3 API, private bucket| s3
  api -.->|signs room token| jitsi
```

| Container | Responsibility | Tech |
|---|---|---|
| nginx | TLS termination, routing, security headers, static assets | nginx |
| Angular SPA | UI for public, student and admin areas | Angular |
| Backend | Business logic, REST API, authorization, event dispatch | Python, FastAPI |
| PostgreSQL | Relational data, one schema per module | PostgreSQL |
| MinIO | Document files (private bucket) | MinIO / S3 API |
| Jitsi | Online sessions (embedded via iframe API) | Jitsi Meet, self-hosted |

## Key characteristics

- **One deployable backend** (modular monolith); modules communicate in-process through domain events and public facades. See [ADR 0001](../decisions/0001-modular-monolith.md).
- **Stateless backend**: state lives in PostgreSQL and object storage.
- **Contract-first frontend**: the Angular client is generated from the exported OpenAPI spec in [../api](../api/README.md).
- **Security at the backend**: the SPA is untrusted; see [security](security.md).

## Related

[backend-architecture](backend-architecture.md) · [frontend-architecture](frontend-architecture.md) · [database-design](database-design.md) · [key-flows](key-flows.md) · [deployment](deployment.md) · [integrations](integrations.md)
