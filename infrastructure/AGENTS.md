# AGENTS.md (infrastructure)

Applies to `infrastructure/` and `docker-compose.yml`. Also read the root [AGENTS.md](../AGENTS.md).

## Layout

- `docker/`: Dockerfiles (backend, frontend) and compose overrides.
- `nginx/`: reverse proxy and security headers.
- `scripts/`: helper scripts (database, backup, seed). Scripts must be idempotent and safe to re-run.

## Docker

- The root `docker-compose.yml` starts the local stack: `frontend`, `backend`, `postgres`, `minio`, `nginx` (and a meeting service such as Jitsi when needed).
- Multi-stage builds, **pinned image versions** (never `latest`), non-root users, healthchecks, `.dockerignore` files.
- Persistent data (Postgres, MinIO) uses named volumes. Never bake data or secrets into images.
- Configuration comes from environment variables; keep `.env.example` complete and never commit `.env`.
- A fresh clone plus a copied `.env` must run with `docker compose up`.

## nginx

- Proxy `/api` to the backend and serve the Angular build.
- Security headers: CSP, HSTS (in production), `X-Content-Type-Options`, frame options, referrer policy.
- Restrict CORS to known origins. Set sensible upload size limits matching the backend.

## Rules

- Don't expose Postgres or MinIO admin ports outside local development.
- Don't run destructive commands (`docker compose down -v`, dropping volumes/databases, wiping buckets) without being asked.
- Scripts that touch data must support a dry-run or confirmation step and never target production by default.
- Any change to ports, volumes or env vars is reflected in `README.md` and `.env.example`.
◊