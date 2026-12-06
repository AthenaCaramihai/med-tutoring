# Security

Status: Draft. Requirements: [NFR-001 to NFR-008](../requirements/non-functional-requirements.md). Roles: [user-roles-and-permissions](../requirements/user-roles-and-permissions.md). Decision: [0005](../decisions/0005-jwt-with-rotating-refresh-tokens.md).

## Threat summary

| Asset | Threat | Main control |
|---|---|---|
| Student documents | Unauthorized access (other student, other grade, guest) | Resource-based policy, private storage, 404 on denied access |
| Accounts | Credential stuffing, brute force | Argon2id, rate limiting, generic errors |
| Tokens | Theft, replay | Short access token, rotating refresh token with reuse detection, HttpOnly cookie |
| Uploads | Malicious files | Type allowlist, size limit, server-side validation, random keys, optional scan |
| Personal data (minors) | Leak, over-collection | Data minimization, no PII in logs, export and delete |
| Admin role | Privilege escalation | No public path to admin; role checked server-side |

## Authentication flow

```mermaid
sequenceDiagram
  participant B as Browser
  participant API as Backend
  participant DB as PostgreSQL
  B->>API: POST /auth/login (email, password)
  API->>DB: verify password hash
  API-->>B: access token (JWT, ~10-15 min) + refresh token (HttpOnly cookie)
  B->>API: request with access token
  API-->>B: 401 when expired
  B->>API: POST /auth/refresh (cookie)
  API->>DB: validate token hash, rotate, store new, revoke old
  API-->>B: new access token + new refresh cookie
  Note over API,DB: Reuse of a revoked token revokes the whole family
```

- Access token carries `sub`, `role`, `exp`; **never** sensitive data.
- Refresh tokens are random, stored **hashed**, bound to a family; reuse of a rotated token revokes the family.
- Logout and student deactivation revoke refresh tokens.

## Authorization

1. **RBAC**: `student` or `admin` required per endpoint (explicitly declared).
2. **Resource-based**: policies in the application layer, for example `DocumentAccessPolicy.can_read(actor, document)`.
3. **Deny by default**; missing policy is a bug.
4. Denied access to a resource the actor should not know exists returns **404**.

```mermaid
flowchart TD
  A[Request to read document D] --> B{Authenticated?}
  B -- no --> X1[401]
  B -- yes --> C{Role admin?}
  C -- yes --> OK[Allow]
  C -- no --> E{D published and an audience<br/>matches student grade or id?}
  E -- yes --> OK
  E -- no --> X2[404]
```

## File security

- Private bucket; no public URLs.
- Download through the API (streamed after the policy check) or a short-lived pre-signed URL.
- Validate content type by inspecting the file, not only the extension; maximum 25 MB; random storage keys; sanitized display names.

## Transport and headers

HTTPS only, HSTS, CSP, `X-Content-Type-Options`, frame options, strict CORS (same origin in production).

## Privacy (GDPR, minors)

- Collect only name, email, grade, optional phone.
- No personal data or document content in logs.
- Right of access and erasure: admin can export and delete a student's data (account, reviews, documents addressed only to them).
- Document retention policy to be decided (open question in [project-overview](../requirements/project-overview.md)).

## Secrets and supply chain

Secrets only in environment or a secret store; `.env` never committed; dependency and secret scanning in CI; pinned image versions.
