# 0009: Python and FastAPI for the backend

- Status: Proposed
- Date: 2026-12-06
- Deciders: Project owner
- Related: [backend-architecture](../architecture/backend-architecture.md), [0002](0002-clean-architecture-and-ddd.md)

## Context

The owner wants to learn machine learning alongside the project. A backend language must support Clean Architecture, typed code and an OpenAPI-first workflow for the Angular client.

## Decision drivers

- Same language for the API and future ML work (OCR, search, question generation).
- First-class OpenAPI generation for the generated Angular client.
- Strong typing and good testing tools.

## Options considered

1. **Python with FastAPI** (SQLAlchemy 2, Alembic, Pydantic v2).
2. **TypeScript with NestJS**: structure similar to Angular, single language across the stack.
3. **Java or Kotlin with Spring Boot**: mature, heavy for this scale.
4. **Django**: batteries included, more opinionated about structure.

## Decision

Propose **Python 3.12+ with FastAPI**, SQLAlchemy 2.x, Alembic and Pydantic v2. Domain and application layers stay framework-free, so the framework choice is contained in `presentation` and `infrastructure`.

## Consequences

### Positive
- ML libraries available directly in the same codebase.
- Automatic OpenAPI; async support.

### Negative / trade-offs
- FastAPI does not impose project structure; the architecture relies on conventions and import-linter.
- Two languages across the stack (Python and TypeScript).
- Async SQLAlchemy and the Repository pattern need care.

## Revisit when

The ML goals change, or NestJS becomes preferable for a single-language stack. Mark this ADR `Accepted` once confirmed.
