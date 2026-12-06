# 0002: Clean Architecture and DDD, organized by feature

- Status: Accepted
- Date: 2026-12-06
- Deciders: Project owner
- Related: [0001](0001-modular-monolith.md), [backend-architecture](../architecture/backend-architecture.md)

## Context

Business rules (especially who may see which document) are the core value and must not be tangled with HTTP or database code. The project must also stay approachable for AI coding agents, which follow explicit structure well.

## Decision drivers

- Testable business rules without a database or web server.
- Replaceable infrastructure (storage, ORM details).
- Consistent structure that humans and agents can follow.

## Options considered

1. **Framework-centric (routers + ORM models everywhere)**: fastest to start, couples rules to the framework.
2. **Clean Architecture with DDD tactical patterns, feature-based modules**.
3. **Full CQRS and event sourcing**: powerful, far beyond current needs.

## Decision

Use **Clean Architecture** with **DDD tactical patterns** (entities, value objects, aggregates, repositories, domain events, use cases) inside each feature module. Dependencies point inward; `domain` and `application` are framework-free. Apply SOLID. Use the **Repository** and **Use Case** patterns.

## Consequences

### Positive
- Business rules are unit-testable in isolation.
- Clear place for every piece of code.
- Infrastructure can change without touching rules.

### Negative / trade-offs
- More files and indirection than a simple CRUD app; risk of over-engineering simple modules (`lessons`, `contact`).
- Mapping between ORM models and domain objects costs effort.

### Follow-ups
- Simple, CRUD-like modules may keep a thin domain; do not add abstractions without need.
- Enforce layers with import-linter.

## Revisit when

A module remains pure CRUD for a long time and the layering adds no value.
