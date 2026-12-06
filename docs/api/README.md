# API

Status: Draft. The **OpenAPI document is the contract** between backend and frontend.

## Files

| File | What | How it is produced |
|---|---|---|
| `openapi.json` | Machine-readable contract (generated) | Exported from the running backend; **never edited by hand** |
| `README.md` | Conventions and endpoint overview (this file) | Written by hand |

Export on every API change (adjust to the real command):

```bash
# from backend/, with the app importable
python -m scripts.export_openapi > ../docs/api/openapi.json
```

CI fails if the exported file differs from the committed one (contract drift check). The Angular client is generated from `openapi.json`.

## Conventions

- Base path `/api/v1`; breaking changes go to `/api/v2`.
- Plural nouns, correct verbs, JSON only (file download and multipart upload excepted).
- IDs are UUIDs; timestamps are ISO 8601 in UTC.
- **Pagination**: `?limit=20&cursor=<opaque>`; responses `{ "items": [...], "next_cursor": "..." | null }`.
- **Auth**: `Authorization: Bearer <access token>`; refresh token is an HttpOnly cookie.
- **Errors**: `application/problem+json` (RFC 9457).

```json
{
  "type": "https://med-tutoring.example/problems/document-not-found",
  "title": "Document not found",
  "status": 404,
  "detail": "No document with this id is available to you.",
  "code": "document.not_found",
  "trace_id": "9f2c..."
}
```

`code` is stable and used by the frontend for translated messages. Validation errors add an `errors` array with `field` and `code`.

| Status | Use |
|---|---|
| 200 / 201 / 204 | OK / created (+ `Location`) / deleted |
| 400 / 422 | Malformed request / validation failed |
| 401 | Missing or invalid credentials |
| 403 | Authenticated but role not allowed for the endpoint |
| 404 | Not found **or not visible to the caller** |
| 409 | Conflict (duplicate, invalid state) |
| 429 | Rate limited |

## Endpoint overview

`Role`: G guest, S student, A admin. Full detail lives in `openapi.json`.

### Auth (identity)

| Method | Path | Role | Purpose |
|---|---|---|---|
| POST | `/auth/login` | G | Log in |
| POST | `/auth/refresh` | G (cookie) | Rotate refresh token, new access token |
| POST | `/auth/logout` | S, A | Revoke refresh token |
| POST | `/auth/change-password` | S, A | Change own password |

### Students (identity)

| Method | Path | Role | Purpose |
|---|---|---|---|
| GET | `/students` | A | List students |
| POST | `/students` | A | Create student |
| PATCH | `/students/{id}` | A | Edit, change grade |
| POST | `/students/{id}/deactivate` | A | Deactivate |
| GET | `/me` | S, A | Current user profile |

### Documents

| Method | Path | Role | Purpose |
|---|---|---|---|
| GET | `/documents` | S, A | S: own audience only; A: all |
| POST | `/documents` | A | Upload (multipart) |
| GET | `/documents/{id}` | S, A | Metadata (404 if not visible) |
| GET | `/documents/{id}/file` | S, A | Download |
| PUT | `/documents/{id}/audience` | A | Set grades or student |
| DELETE | `/documents/{id}` | A | Delete |

### Sessions

| Method | Path | Role | Purpose |
|---|---|---|---|
| GET | `/sessions` | S, A | Sessions visible to caller |
| POST | `/sessions` | A | Create |
| POST | `/sessions/{id}/join` | S, A | Get room token |
| POST | `/sessions/{id}/end` | A | End session |

### Reviews

| Method | Path | Role | Purpose |
|---|---|---|---|
| GET | `/reviews` | G | Approved reviews + summary |
| PUT | `/reviews/me` | S | Create or update own review (pending) |
| GET | `/reviews/pending` | A | Moderation queue |
| POST | `/reviews/{id}/approve` | A | Approve |
| POST | `/reviews/{id}/hide` | A | Hide |

### Public content

| Method | Path | Role | Purpose |
|---|---|---|---|
| GET | `/lessons` | G | Lessons (filter by `grade`, `domain`) |
| GET | `/faq` | G | FAQ items |
| GET | `/contact` | G | Numbers and message templates |
| PUT | `/lessons/{id}`, `/faq/{id}`, `/contact` | A | Edit content |

### Operations

| Method | Path | Role | Purpose |
|---|---|---|---|
| GET | `/health` | G | Liveness and readiness (outside `/api/v1`) |

## Rules for changes

1. Update code, then re-export `openapi.json` in the same PR.
2. Additive changes are fine; removing or renaming fields is breaking (new version).
3. Every endpoint documents its role requirement, success response and error responses in the OpenAPI schema.
