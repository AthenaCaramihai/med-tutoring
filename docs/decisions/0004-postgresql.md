# 0004: PostgreSQL as the database

- Status: Accepted
- Date: 2026-12-06
- Deciders: Project owner
- Related: [database-design](../architecture/database-design.md)

## Context

The data is relational (users, documents, audiences, reviews, sessions) with integrity rules (for example exactly one audience target per row).

## Decision drivers

- Strong consistency and constraints.
- Maturity, tooling and Docker support.
- Room for later needs (full-text search, JSON, vectors for ML).

## Options considered

1. **PostgreSQL**.
2. **MySQL / MariaDB**.
3. **MongoDB** (document store).
4. **SQLite**.

## Decision

Use **PostgreSQL**, one schema per module, UUID keys, `timestamptz` in UTC, migrations with Alembic.

## Consequences

### Positive
- Constraints (CHECK, UNIQUE) enforce rules at the data level.
- Full-text search and extensions (for example `pgvector`) are available later for ML features.

### Negative / trade-offs
- Needs a running server and backups, unlike SQLite.
- Per-module schemas require discipline to avoid cross-module joins.

## Revisit when

Data shape becomes mostly unstructured or scale exceeds a single node.
