# Deployment and environments

Status: Draft. Details of Docker and nginx rules: [infrastructure/AGENTS.md](../../infrastructure/AGENTS.md).

## Environments

| Environment | Purpose | How it runs |
|---|---|---|
| Local | Development | `docker compose up -d --build` |
| CI | Lint, tests, build, smoke test | Ephemeral containers |
| Production | Live site | Docker Compose on a single VPS (initially) behind nginx with TLS |

A single server is enough for the expected load ([NFR-012](../requirements/non-functional-requirements.md)). Moving to a managed platform later does not change the architecture.

## Compose topology

```mermaid
flowchart LR
  subgraph net[internal network]
    nginx --> backend
    nginx --> frontend[frontend static]
    nginx --> jitsi
    backend --> postgres[(postgres)]
    backend --> minio[(minio)]
  end
  internet((Internet)) -->|443| nginx
  postgres --- vpg[[volume: pgdata]]
  minio --- vm[[volume: miniodata]]
```

- Only nginx publishes ports to the host. Postgres and MinIO are reachable only inside the network.
- Named volumes hold data; backups are taken from them (see below).

## Application logs

The backend writes application and Uvicorn logs to stdout/stderr. Docker's `local` logging driver stores and rotates them, retaining up to three 10 MB files per backend container. View them with `docker compose logs -f backend`; the files are managed by Docker and are not stored in the repository.

## Configuration

Environment variables, documented in `.env.example`. Typical groups: database URL, JWT secret and lifetimes, storage endpoint and credentials, allowed origins, Jitsi domain and secret, contact defaults.

## CI pipeline (target)

```mermaid
flowchart LR
  push[push / PR] --> lint[lint + format + types]
  lint --> arch[import-linter]
  arch --> test[unit + integration tests]
  test --> api[export OpenAPI + diff]
  api --> build[build images]
  build --> smoke[compose up + smoke test]
```

## Backups and recovery

- Daily `pg_dump` and object storage snapshot, 30-day retention ([NFR-030](../requirements/non-functional-requirements.md)).
- Restore procedure documented and tested before launch.
- Migrations run at deploy time with `alembic upgrade head`; rollbacks are forward-fixes unless a migration is explicitly reversible.
