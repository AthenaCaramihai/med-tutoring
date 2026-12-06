# Backend architecture

Status: Draft. Rules for contributors live in [backend/AGENTS.md](../../backend/AGENTS.md); this page explains the design.

Principles: **Modular Monolith**, **Clean Architecture**, **DDD**, feature-based modules, SOLID. Decisions: [0001](../decisions/0001-modular-monolith.md), [0002](../decisions/0002-clean-architecture-and-ddd.md).

## Module map

```mermaid
flowchart LR
  subgraph shared[shared_kernel]
    sk[base types, events, clock, ids]
  end

  identity[identity<br/>users, roles, tokens, student profile]
  documents[documents<br/>files, audience, access policy]
  lessons[lessons<br/>public lessons, FAQ]
  reviews[reviews<br/>ratings, moderation]
  sessions[sessions<br/>online rooms]
  contact[contact<br/>WhatsApp/SMS templates]

  documents -. "reads student grade via<br/>identity public facade" .-> identity
  sessions -. "reads student grade via<br/>identity public facade" .-> identity
  reviews -. "reads student name via<br/>identity public facade" .-> identity
  identity -- "StudentDeactivated (event)" --> documents
  identity -- "StudentDeactivated (event)" --> sessions
  identity -- "StudentDeactivated (event)" --> reviews
```

- Dotted arrows: a call to another module's **public facade** (plain DTOs).
- Solid arrows: **domain events**, dispatched in-process after commit.
- No module imports another's `domain`, `application` or `infrastructure`.

## Layers inside a module

```mermaid
flowchart TB
  subgraph module[one module]
    pres[presentation<br/>FastAPI routers, schemas]
    app[application<br/>use cases, ports, policies]
    dom[domain<br/>entities, value objects, events,<br/>repository interfaces]
    infra[infrastructure<br/>SQLAlchemy repos, storage adapters]
  end
  pres --> app
  app --> dom
  infra --> app
  infra --> dom
```

Dependencies point inward. `domain` has no framework imports.

## Request lifecycle

```mermaid
sequenceDiagram
  participant C as Client
  participant R as Router (presentation)
  participant U as Use case (application)
  participant P as Policy (application)
  participant Repo as Repository (infra)
  participant D as Aggregate (domain)
  participant B as Event bus
  C->>R: HTTP request + JWT
  R->>R: authenticate, validate schema
  R->>U: command / query DTO
  U->>P: authorize(actor, resource)
  U->>Repo: load aggregate
  U->>D: call behavior
  D-->>U: new state + domain events
  U->>Repo: save (one transaction)
  U->>B: publish events after commit
  U-->>R: result DTO
  R-->>C: HTTP response (problem+json on error)
```

## Module responsibilities

| Module | Aggregates / key concepts | Public facade offers | Emits events |
|---|---|---|---|
| identity | User, RefreshToken, StudentProfile | `get_student(id)`, `get_students_by_grade(grade)` | `StudentRegistered`, `StudentDeactivated`, `StudentGradeChanged` |
| documents | Document (with audiences) | `can_student_access(doc_id, student_id)` | `DocumentPublished`, `DocumentDeleted` |
| lessons | Lesson, FaqItem | public content queries | none |
| reviews | Review | rating summary | `ReviewSubmitted`, `ReviewApproved` |
| sessions | TutoringSession | `join_token(session_id, user)` | `SessionStarted`, `SessionEnded` |
| contact | ContactSettings | templates and numbers | none |

## Cross-cutting concerns

- **Unit of work** per request; events dispatched after commit; handlers idempotent.
- **Errors**: domain errors mapped to `application/problem+json` in presentation. See [api/README](../api/README.md).
- **Authorization**: policy objects in `application`, enforced in use cases. See [security](security.md).
- **Configuration**: typed settings from environment variables.
- **Logging**: structured JSON, correlation ID, no personal data.
