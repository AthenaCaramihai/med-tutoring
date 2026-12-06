# 0003: Angular with a feature-based structure

- Status: Accepted
- Date: 2026-12-06
- Deciders: Project owner
- Related: [frontend-architecture](../architecture/frontend-architecture.md)

## Context

The owner wants to learn Angular. The UI has three areas (public, student, admin) and an embedded meeting room.

## Decision drivers

- Learning goal (Angular).
- Strong conventions, TypeScript, built-in routing, forms and DI.
- Structure that scales by feature.

## Options considered

1. **Angular** (standalone components, signals).
2. **React** with a router and state library.
3. **Server-rendered pages** (templates) with light JavaScript.

## Decision

Use **Angular** with standalone components, signals, lazy-loaded feature routes and a feature-based folder structure (`core`, `shared`, `layout`, `features/*`). The API client is generated from OpenAPI.

## Consequences

### Positive
- Opinionated structure helps consistency; matches the backend's feature-based thinking.
- Strong typing end to end with a generated client.

### Negative / trade-offs
- Heavier than needed for public marketing pages; SEO needs attention (consider SSR or prerendering for public routes).
- Steeper learning curve than simpler options.

### Follow-ups
- Evaluate Angular SSR/prerendering for public pages if search visibility matters.

## Revisit when

SEO or performance of the public site proves insufficient, or the public site and the app are split.
