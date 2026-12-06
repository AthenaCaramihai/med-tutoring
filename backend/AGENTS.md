# AGENTS.md (backend)

Applies to everything under `backend/`. Also read the root [AGENTS.md](../AGENTS.md).
Stack: **Python 3.12+, FastAPI, SQLAlchemy 2.x, Alembic, Pydantic v2, PostgreSQL**. If the code in this folder uses a different stack, trust the code and update this file.

## Architecture

**Modular Monolith** with **Clean Architecture** and **DDD**, organized by feature (domain module).

Planned modules (adjust to reality): `identity` (users, roles, refresh tokens, student profile with grade), `documents` (metadata, files, audience), `lessons` (public lesson/FAQ content), `reviews` (stars, comments, moderation), `sessions` (online meetings), `contact` (WhatsApp/SMS templates), `shared_kernel` (tiny, stable, dependency-free base types only).

```
backend/src/<module>/
├── domain/          # entities, aggregates, value objects, domain services, domain events, repository interfaces
├── application/     # use cases (commands/queries), DTOs, ports (storage, clock, email...), authorization policies
├── infrastructure/  # SQLAlchemy models + repositories, storage adapters, external clients
├── presentation/    # FastAPI routers, request/response schemas, dependency wiring
└── public.py        # the only thing other modules may import
```

### Dependency rule
`presentation -> application -> domain` and `infrastructure -> application -> domain`. Dependencies point inward only.
- `domain/`: pure Python. No FastAPI, SQLAlchemy, HTTP or I/O imports.
- `application/`: depends on `domain/` and abstract ports only.
- Enforce with **import-linter** contracts (`lint-imports`). If a contract is missing for a new module, add it.

### Module boundaries
- A module never imports another module's `domain`, `application` or `infrastructure`.
- Interact via **domain events** (preferred) or the other module's `public.py` facade using plain DTOs.
- No cross-module joins or foreign keys; reference other aggregates **by ID only**.
- Build every module as if it could be extracted into a service later.

### DDD
- Entities have identity; value objects are immutable and compared by value (`Email`, `Grade`, `StarRating`).
- Aggregates protect invariants; one repository per aggregate root; one transaction per aggregate change.
- Use the ubiquitous language from `docs/requirements/`. Validate in the domain, not only in request schemas.
- Raise explicit domain errors; map them to HTTP only in `presentation/`.

### Use cases and repositories
- One use case per class/function, named by intent: `PublishDocumentToClass`, `ApproveReview`.
- Use cases orchestrate: load aggregate, call domain behavior, persist, publish events. No business rules in routers or repositories.
- Repository interfaces live in `domain/` (or `application/ports`), implementations in `infrastructure/`. They return domain objects, never ORM models.
- Read-heavy listings may use query handlers returning DTOs directly.

### Domain events
- Immutable, past tense, domain language: `DocumentPublished`, `ReviewApproved`.
- Raised by aggregates, dispatched in-process by the unit of work **after commit**. Handlers must be idempotent.
- Carry IDs and minimal data. If cross-restart reliability is needed, propose a transactional outbox via ADR first.

## API (REST)

- Base path `/api/v1`, plural nouns, correct verbs and status codes (201 + `Location`, 204, 409, 422).
- Errors: **problem+json (RFC 9457)** with a stable `code` for the frontend. Never leak stack traces or internals.
- Paginate lists; explicit sorting params.
- Schemas are separate from domain objects; never return entities or ORM models.
- OpenAPI is the contract: export to `docs/api/openapi.json` on every API change. The frontend client is generated from it.
- Every endpoint declares its required role/permission. Public endpoints are an explicit allowlist (lessons, FAQ, approved reviews, contact info).

## Authentication and authorization

- Passwords: Argon2id. Never log or return them.
- **JWT access token** (~10-15 min) + **refresh token** rotated on every use, stored hashed, revocable, with reuse detection. Prefer an `HttpOnly; Secure; SameSite` cookie for the refresh token.
- Student accounts are created by the admin or by invitation, not open self-registration, unless a requirement says otherwise.
- Rate-limit login, refresh and password reset.
- **RBAC**: `student`, `admin`. **Resource-based** policies in `application/` (e.g. `DocumentAccessPolicy`), unit-tested:
  - A student reads a document only if its audience is **their grade/class** or **that student**.
  - Only `admin` uploads, scans, publishes, re-targets or deletes documents, and approves/hides reviews.
  - Only authenticated students submit reviews.
- Deny by default. A missing policy is a bug. Re-check roles against the database for sensitive actions.

## Files and uploads

- Storage behind a port (S3-compatible, MinIO in dev). Random storage keys, sanitized filenames.
- Allowlist MIME types and extensions (PDF, images, DOCX); verify content server-side; enforce max size; optional malware-scan hook.
- Serve only through authorized endpoints or short-lived pre-signed URLs.

## Database

- **Alembic** migrations for every schema change. Never edit an applied migration; add a new one.
- One PostgreSQL schema (or table prefix) per module. `snake_case` plural tables, UUID primary keys generated in the app.
- Timestamps are `timestamptz` in UTC (`created_at`, `updated_at`); display timezone is `Europe/Bucharest`.
- Index FK-like and frequently filtered columns (e.g. `documents.audience_grade`, `documents.audience_student_id`).
- No business logic in triggers or stored procedures unless an ADR says so.

## Testing

- **Domain**: pure unit tests, no mocks. Cover invariants and access policies.
- **Application**: use-case tests with in-memory fakes for repositories and ports.
- **Integration/API**: real PostgreSQL and storage (Testcontainers or compose test service), never SQLite. Check status codes, error format and auth.
- **Architecture**: import-linter contracts.
- A bug fix starts with a failing test. Every authorization rule gets **negative tests** (a student must NOT see another class's or another student's document).

## Code style

- Ruff (lint + format), full type hints, `mypy --strict` on `domain/` and `application/`.
- Prefer frozen dataclasses for value objects. No wildcard imports. Intent-revealing names in domain language.
- Structured JSON logs with a correlation ID; no personal data in logs.
- Configuration via typed settings read from environment variables.
- Comments explain *why*. Delete dead code.

## Commands (run from `backend/`)

```bash
pytest                          # all tests
pytest -m "not integration"     # fast unit tests
ruff check . && ruff format --check .
mypy src
lint-imports                    # architecture contracts
alembic revision --autogenerate -m "message"
alembic upgrade head
```

Adjust to the real scripts if they differ, and keep this section accurate.
# AGENTS.md (backend)

Applies to everything under `backend/`. Also read the root [AGENTS.md](../AGENTS.md).
Stack: **Python 3.12+, FastAPI, SQLAlchemy 2.x, Alembic, Pydantic v2, PostgreSQL**. If the code in this folder uses a different stack, trust the code and update this file.

## Architecture

**Modular Monolith** with **Clean Architecture** and **DDD**, organized by feature (domain module).

Planned modules (adjust to reality): `identity` (users, roles, refresh tokens, student profile with grade), `documents` (metadata, files, audience), `lessons` (public lesson/FAQ content), `reviews` (stars, comments, moderation), `sessions` (online meetings), `contact` (WhatsApp/SMS templates), `shared_kernel` (tiny, stable, dependency-free base types only).

```
backend/src/<module>/
├── domain/          # entities, aggregates, value objects, domain services, domain events, repository interfaces
├── application/     # use cases (commands/queries), DTOs, ports (storage, clock, email...), authorization policies
├── infrastructure/  # SQLAlchemy models + repositories, storage adapters, external clients
├── presentation/    # FastAPI routers, request/response schemas, dependency wiring
└── public.py        # the only thing other modules may import
```

### Dependency rule
`presentation -> application -> domain` and `infrastructure -> application -> domain`. Dependencies point inward only.
- `domain/`: pure Python. No FastAPI, SQLAlchemy, HTTP or I/O imports.
- `application/`: depends on `domain/` and abstract ports only.
- Enforce with **import-linter** contracts (`lint-imports`). If a contract is missing for a new module, add it.

### Module boundaries
- A module never imports another module's `domain`, `application` or `infrastructure`.
- Interact via **domain events** (preferred) or the other module's `public.py` facade using plain DTOs.
- No cross-module joins or foreign keys; reference other aggregates **by ID only**.
- Build every module as if it could be extracted into a service later.

### DDD
- Entities have identity; value objects are immutable and compared by value (`Email`, `Grade`, `StarRating`).
- Aggregates protect invariants; one repository per aggregate root; one transaction per aggregate change.
- Use the ubiquitous language from `docs/requirements/`. Validate in the domain, not only in request schemas.
- Raise explicit domain errors; map them to HTTP only in `presentation/`.

### Use cases and repositories
- One use case per class/function, named by intent: `PublishDocumentToClass`, `ApproveReview`.
- Use cases orchestrate: load aggregate, call domain behavior, persist, publish events. No business rules in routers or repositories.
- Repository interfaces live in `domain/` (or `application/ports`), implementations in `infrastructure/`. They return domain objects, never ORM models.
- Read-heavy listings may use query handlers returning DTOs directly.

### Domain events
- Immutable, past tense, domain language: `DocumentPublished`, `ReviewApproved`.
- Raised by aggregates, dispatched in-process by the unit of work **after commit**. Handlers must be idempotent.
- Carry IDs and minimal data. If cross-restart reliability is needed, propose a transactional outbox via ADR first.

## API (REST)

- Base path `/api/v1`, plural nouns, correct verbs and status codes (201 + `Location`, 204, 409, 422).
- Errors: **problem+json (RFC 9457)** with a stable `code` for the frontend. Never leak stack traces or internals.
- Paginate lists; explicit sorting params.
- Schemas are separate from domain objects; never return entities or ORM models.
- OpenAPI is the contract: export to `docs/api/openapi.json` on every API change. The frontend client is generated from it.
- Every endpoint declares its required role/permission. Public endpoints are an explicit allowlist (lessons, FAQ, approved reviews, contact info).

## Authentication and authorization

- Passwords: Argon2id. Never log or return them.
- **JWT access token** (~10-15 min) + **refresh token** rotated on every use, stored hashed, revocable, with reuse detection. Prefer an `HttpOnly; Secure; SameSite` cookie for the refresh token.
- Student accounts are created by the admin or by invitation, not open self-registration, unless a requirement says otherwise.
- Rate-limit login, refresh and password reset.
- **RBAC**: `student`, `admin`. **Resource-based** policies in `application/` (e.g. `DocumentAccessPolicy`), unit-tested:
  - A student reads a document only if its audience is **their grade/class** or **that student**.
  - Only `admin` uploads, scans, publishes, re-targets or deletes documents, and approves/hides reviews.
  - Only authenticated students submit reviews.
- Deny by default. A missing policy is a bug. Re-check roles against the database for sensitive actions.

## Files and uploads

- Storage behind a port (S3-compatible, MinIO in dev). Random storage keys, sanitized filenames.
- Allowlist MIME types and extensions (PDF, images, DOCX); verify content server-side; enforce max size; optional malware-scan hook.
- Serve only through authorized endpoints or short-lived pre-signed URLs.

## Database

- **Alembic** migrations for every schema change. Never edit an applied migration; add a new one.
- One PostgreSQL schema (or table prefix) per module. `snake_case` plural tables, UUID primary keys generated in the app.
- Timestamps are `timestamptz` in UTC (`created_at`, `updated_at`); display timezone is `Europe/Bucharest`.
- Index FK-like and frequently filtered columns (e.g. `documents.audience_grade`, `documents.audience_student_id`).
- No business logic in triggers or stored procedures unless an ADR says so.

## Testing

- **Domain**: pure unit tests, no mocks. Cover invariants and access policies.
- **Application**: use-case tests with in-memory fakes for repositories and ports.
- **Integration/API**: real PostgreSQL and storage (Testcontainers or compose test service), never SQLite. Check status codes, error format and auth.
- **Architecture**: import-linter contracts.
- A bug fix starts with a failing test. Every authorization rule gets **negative tests** (a student must NOT see another class's or another student's document).

## Code style

- Ruff (lint + format), full type hints, `mypy --strict` on `domain/` and `application/`.
- Prefer frozen dataclasses for value objects. No wildcard imports. Intent-revealing names in domain language.
- Structured JSON logs with a correlation ID; no personal data in logs.
- Configuration via typed settings read from environment variables.
- Comments explain *why*. Delete dead code.

## Commands (run from `backend/`)

```bash
pytest                          # all tests
pytest -m "not integration"     # fast unit tests
ruff check . && ruff format --check .
mypy src
lint-imports                    # architecture contracts
alembic revision --autogenerate -m "message"
alembic upgrade head
```

Adjust to the real scripts if they differ, and keep this section accurate.
