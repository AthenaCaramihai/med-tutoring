# 0006: S3-compatible object storage (MinIO)

- Status: Proposed
- Date: 2026-12-06
- Deciders: Project owner
- Related: [integrations](../architecture/integrations.md), [security](../architecture/security.md)

## Context

Documents (PDF, images, DOCX) must be stored privately and served only to authorized users.

## Decision drivers

- Keep files out of the database and the web root.
- Same code for local development and production.
- Easy migration to a cloud provider later.

## Options considered

1. **Local filesystem volume**.
2. **MinIO (S3 API) in Docker**.
3. **Managed cloud storage** (S3, R2, and similar).
4. **Files in PostgreSQL** (bytea or large objects).

## Decision

Use an **S3-compatible store**, **MinIO** in Docker locally and in the first production setup, behind a `FileStorage` port with an S3 adapter. Private bucket, random object keys.

## Consequences

### Positive
- Provider-independent; teaches a widely used API.
- Pre-signed URLs available when direct downloads are useful.

### Negative / trade-offs
- One more container to run, secure and back up.
- Slightly more setup than a filesystem volume.

## Revisit when

Operating MinIO becomes a burden; move to a managed S3-compatible service without code changes outside the adapter.
