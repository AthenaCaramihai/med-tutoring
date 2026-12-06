# 0001: Use a Modular Monolith

- Status: Accepted
- Date: 2026-12-06
- Deciders: Project owner
- Related: [system-overview](../architecture/system-overview.md), [backend-architecture](../architecture/backend-architecture.md)

## Context

The system has several business areas (identity, documents, lessons, reviews, sessions, contact) and will grow. It is built and operated by one person, who is also learning the stack. Load is small (see NFR-012).

## Decision drivers

- Low operational complexity for a single maintainer.
- Clear boundaries so the code stays understandable as it grows.
- Option to extract a module later if ever needed.
- A good learning vehicle for DDD and Clean Architecture.

## Options considered

1. **Microservices**: independent deployables per area.
2. **Traditional layered monolith**: technical layers shared by all features.
3. **Modular Monolith**: one deployable, strictly separated feature modules.

## Decision

Use a **Modular Monolith**. Each module owns its domain, use cases, persistence schema and API. Modules interact only through domain events and small public facades.

## Consequences

### Positive
- One deployment, one database server, simple local setup.
- Transactions are simple inside a module; refactoring across modules is cheap.
- Boundaries are explicit and testable.

### Negative / trade-offs
- Boundaries are enforced by discipline and tooling, not by the network; they can erode without checks.
- A single runtime means a bug in one module can affect all.
- Scaling is vertical unless a module is extracted.

### Follow-ups
- Enforce boundaries with import-linter in CI (NFR-050).
- No foreign keys between module schemas.

## Revisit when

A module needs independent scaling, a separate team, or a different technology.
