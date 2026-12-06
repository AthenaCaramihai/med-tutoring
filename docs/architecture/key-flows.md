# Key flows

Status: Draft. Sequence diagrams for the flows that matter most. They double as acceptance walkthroughs for [functional requirements](../requirements/functional-requirements.md).

## 1. Admin publishes a document to a grade (FR-020, FR-022)

```mermaid
sequenceDiagram
  actor A as Admin
  participant FE as Angular
  participant API as Backend (documents)
  participant S3 as Object storage
  participant DB as PostgreSQL
  A->>FE: choose file, title, audience = grade 12
  FE->>API: POST /api/v1/documents (multipart)
  API->>API: authorize admin, validate type and size
  API->>S3: store file under random key
  API->>DB: insert document + audience, status = published
  API-->>FE: 201 Created + Location
  API--)API: publish DocumentPublished (after commit)
  FE-->>A: success message
```

## 2. Student lists and downloads documents (FR-023, FR-024)

```mermaid
sequenceDiagram
  actor St as Student (grade 12)
  participant FE as Angular
  participant API as Backend (documents)
  participant ID as identity facade
  participant DB as PostgreSQL
  participant S3 as Object storage
  St->>FE: open Documents
  FE->>API: GET /api/v1/documents
  API->>ID: get student grade
  API->>DB: audience query (grade 12 OR this student)
  API-->>FE: class documents + personal documents
  St->>FE: click Download
  FE->>API: GET /api/v1/documents/{id}/file
  API->>API: DocumentAccessPolicy.can_read
  alt allowed
    API->>S3: stream file
    API-->>FE: 200 file
  else not in audience
    API-->>FE: 404
  end
```

## 3. Student joins an online session (FR-030)

See the sequence in [integrations](integrations.md#meeting-integration).

## 4. Student submits a review, admin moderates (FR-040, FR-041)

```mermaid
stateDiagram-v2
  [*] --> Pending: student submits
  Pending --> Approved: admin approves
  Pending --> Hidden: admin hides
  Approved --> Hidden: admin hides
  Hidden --> Approved: admin approves
  Approved --> Pending: student edits
  Hidden --> Pending: student edits
```

Only `Approved` reviews appear on the public page.

## 5. Student deactivated (FR-013)

```mermaid
sequenceDiagram
  actor A as Admin
  participant ID as identity
  participant BUS as Event bus
  participant R as reviews
  participant SE as sessions
  A->>ID: deactivate student
  ID->>ID: set inactive, revoke refresh tokens
  ID--)BUS: StudentDeactivated
  BUS--)R: hide pending reviews
  BUS--)SE: remove student from open sessions
```

## Document lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft: upload
  Draft --> Published: audience set and published
  Published --> Published: audience changed
  Published --> Deleted: admin deletes
  Draft --> Deleted: admin deletes
  Deleted --> [*]
```
