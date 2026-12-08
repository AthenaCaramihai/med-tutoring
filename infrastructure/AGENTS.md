# AGENTS.md (infrastructure)

Applies to `infrastructure/` and `compose.yaml`. Also read the root [AGENTS.md](../AGENTS.md).

## Layout

- The Compose stack is defined in the repository-root `compose.yaml`.
- Dockerfiles and `.dockerignore` files live in `backend/` and `frontend/`.
- Add deployment subdirectories here when those assets are introduced.

## Docker

- The root `compose.yaml` starts the local stack. Keep this description aligned with the services actually defined there.
- Multi-stage builds, **pinned image versions** (never `latest`), non-root users, healthchecks, `.dockerignore` files.
- Persistent data (Postgres, MinIO) uses named volumes. Never bake data or secrets into images.
- Configuration comes from environment variables; keep `.env.example` complete and never commit `.env`.
- A fresh clone plus a copied `.env` must run with `docker compose up`.

## Reverse proxy (when configured)

- Proxy `/api` to the backend and serve the Angular build.
- Security headers: CSP, HSTS (in production), `X-Content-Type-Options`, frame options, referrer policy.
- Restrict CORS to known origins. Set sensible upload size limits matching the backend.

## Rules

- Don't expose Postgres or MinIO admin ports outside local development.
- Don't run destructive commands (`docker compose down -v`, dropping volumes/databases, wiping buckets) without being asked.
- Scripts that touch data must support a dry-run or confirmation step and never target production by default.
- Any change to ports, volumes or env vars is reflected in `README.md` and `.env.example`.
◊