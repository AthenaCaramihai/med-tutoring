# 0005: JWT access tokens with rotating refresh tokens

- Status: Accepted
- Date: 2026-12-06
- Deciders: Project owner
- Related: [security](../architecture/security.md), [roles](../requirements/user-roles-and-permissions.md)

## Context

An SPA talks to a REST API. Two roles exist. Students may be minors, so sessions must be revocable (for example when a student is deactivated).

## Decision drivers

- Stateless API requests.
- Ability to revoke sessions.
- Resistance to token theft and XSS.

## Options considered

1. **Server-side sessions with a session cookie**.
2. **Long-lived JWT only**.
3. **Short-lived JWT access token + rotating refresh token**.
4. **External identity provider** (for example Keycloak).

## Decision

Use a **short-lived JWT access token (10-15 minutes)** and a **rotating, hashed, revocable refresh token** with reuse detection, delivered in an `HttpOnly; Secure; SameSite` cookie. Authorization combines **RBAC** (role) with **resource-based policies**.

## Consequences

### Positive
- Stateless API calls; revocation through refresh tokens.
- Stolen refresh token reuse is detected and the family revoked.

### Negative / trade-offs
- More moving parts than plain sessions (rotation, families, cleanup job).
- Access tokens cannot be revoked before expiry, so lifetime stays short.
- Cookie-based refresh needs CSRF consideration (SameSite and a custom header).

### Follow-ups
- Rate limiting on login and refresh.
- Periodic cleanup of expired tokens.

## Revisit when

More roles, social login or multiple tutors appear; then consider an identity provider.
