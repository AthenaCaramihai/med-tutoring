# Database design

Status: Draft. PostgreSQL, one **schema per module**, UUID primary keys, `timestamptz` in UTC. Migrations with Alembic. Decision: [0004](../decisions/0004-postgresql.md).

**Cross-module rule**: no foreign keys between schemas. Columns like `student_id` in `documents` or `reviews` are plain UUIDs that reference `identity.users.id` **by convention only**. Integrity is kept by use cases and domain events.

## identity

```mermaid
erDiagram
  USERS {
    uuid id PK
    text email UK
    text password_hash
    text role "student | admin"
    boolean is_active
    timestamptz created_at
    timestamptz updated_at
  }
  STUDENT_PROFILES {
    uuid user_id PK
    text full_name
    smallint grade "9..12"
    text phone "optional"
  }
  REFRESH_TOKENS {
    uuid id PK
    uuid user_id FK
    uuid family_id "rotation family"
    text token_hash UK
    timestamptz expires_at
    timestamptz revoked_at
    uuid replaced_by
  }
  USERS ||--o| STUDENT_PROFILES : "has (students only)"
  USERS ||--o{ REFRESH_TOKENS : owns
```

## documents

```mermaid
erDiagram
  DOCUMENTS {
    uuid id PK
    text title
    text description
    text storage_key UK "random key in bucket"
    text mime_type
    bigint size_bytes
    uuid uploaded_by "admin user id (by reference)"
    text status "draft | published"
    timestamptz created_at
    timestamptz published_at
  }
  DOCUMENT_AUDIENCES {
    uuid id PK
    uuid document_id FK
    smallint grade "nullable"
    uuid student_id "nullable, by reference"
  }
  DOCUMENTS ||--o{ DOCUMENT_AUDIENCES : "visible to"
```

Constraint: each `DOCUMENT_AUDIENCES` row has **exactly one** of `grade` or `student_id` set (CHECK). Indexes on `(grade)` and `(student_id)` for the access query.

## reviews

```mermaid
erDiagram
  REVIEWS {
    uuid id PK
    uuid student_id UK "one review per student"
    smallint rating "1..5"
    text comment
    text status "pending | approved | hidden"
    timestamptz created_at
    timestamptz moderated_at
  }
```

## sessions

```mermaid
erDiagram
  TUTORING_SESSIONS {
    uuid id PK
    text title
    text room_name UK
    smallint grade "nullable"
    uuid student_id "nullable, by reference"
    text status "scheduled | open | ended"
    timestamptz scheduled_at
    timestamptz started_at
    timestamptz ended_at
  }
```

## lessons and contact

```mermaid
erDiagram
  LESSONS {
    uuid id PK
    text title
    text domain "inorganic | organic | problems | admission"
    smallint grade "nullable"
    text description
    int position
    boolean is_published
  }
  FAQ_ITEMS {
    uuid id PK
    text question
    text answer
    int position
    boolean is_published
  }
  CONTACT_SETTINGS {
    uuid id PK
    text whatsapp_number
    text sms_number
    text whatsapp_template
    text sms_template
  }
```

## The access query (documents)

A student sees a document when a matching audience row exists:

```sql
SELECT d.*
FROM documents.documents d
JOIN documents.document_audiences a ON a.document_id = d.id
WHERE d.status = 'published'
  AND (a.grade = :student_grade OR a.student_id = :student_id);
```

`:student_grade` is obtained from the identity module's facade, never joined across schemas.

## Conventions

`snake_case`, plural table names, `created_at` / `updated_at` everywhere, soft state via `status` columns where history matters, no business logic in triggers.
