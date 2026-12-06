# Architecture Decision Records (ADR)

An ADR captures **one significant decision**, why it was taken, what else was considered and what it costs. Format: lightweight [MADR](https://adr.github.io/madr/). Start from [0000-template.md](0000-template.md).

## Rules

- One decision per file, named `NNNN-short-title.md` (4 digits, never reused or renumbered).
- ADRs are **immutable once Accepted**. To change a decision, write a new ADR and mark the old one `Superseded by NNNN`.
- Write an ADR when a choice is expensive to reverse, affects several modules, or someone will later ask "why?". Don't write one for small local choices.
- Always list **negative consequences** honestly.
- Status: `Proposed` -> `Accepted` -> `Superseded` / `Deprecated` / `Rejected`.

## Index

| # | Decision | Status |
|---|---|---|
| [0001](0001-modular-monolith.md) | Modular Monolith | Accepted |
| [0002](0002-clean-architecture-and-ddd.md) | Clean Architecture and DDD, feature-based | Accepted |
| [0003](0003-angular-feature-based-frontend.md) | Angular with feature-based structure | Accepted |
| [0004](0004-postgresql.md) | PostgreSQL as the database | Accepted |
| [0005](0005-jwt-with-rotating-refresh-tokens.md) | JWT access tokens with rotating refresh tokens | Accepted |
| [0006](0006-s3-compatible-object-storage.md) | S3-compatible object storage (MinIO) | Proposed |
| [0007](0007-jitsi-for-online-sessions.md) | Jitsi Meet for online sessions | Proposed |
| [0008](0008-contact-via-deep-links.md) | WhatsApp and SMS through deep links | Accepted |
| [0009](0009-python-fastapi-backend.md) | Python and FastAPI for the backend | Proposed |
