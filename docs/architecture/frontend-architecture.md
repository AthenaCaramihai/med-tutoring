# Frontend architecture

Status: Draft. Rules for contributors: [frontend/AGENTS.md](../../frontend/AGENTS.md). Decision: [0003](../decisions/0003-angular-feature-based-frontend.md).

## Structure

```mermaid
flowchart TB
  subgraph app[src/app]
    core[core<br/>auth, interceptors, guards, config]
    shared[shared<br/>presentational components, pipes, utils]
    layout[layout<br/>shell, header, footer, sidebar]
    subgraph features[features, lazy loaded]
      pub[home / about / lessons / faq / reviews]
      auth[auth]
      stu[student-area]
      adm[admin-area]
      meet[meeting]
    end
  end
  features --> shared
  features --> core
  layout --> core
```

Rules: a feature never imports another feature; shared code goes to `shared/` or `core/`.

## Routes and access

| Area | Path | Access | Guard |
|---|---|---|---|
| Home, About, Lessons, FAQ | `/`, `/lectii`, `/intrebari` | Guest | none |
| Reviews | `/review-uri` | Guest (read), Student (write) | auth for the form |
| Login | `/autentificare` | Guest | redirect if logged in |
| Student area | `/elev/**` | Student | `studentGuard` |
| Admin area | `/admin/**` | Admin | `adminGuard` |
| Online room | `/sala/:sessionId` | Student (addressed) or Admin | `authGuard` |

Guards are **UX only**; the backend decides access.

## State management

- **Signals** for local and derived state; RxJS for streams (HTTP, events).
- Server state is fetched through feature services and cached in signals; no global store until a real need appears (ADR required).

## API access

```mermaid
flowchart LR
  comp[Component] --> svc[Feature service]
  svc --> gen[Generated API client]
  gen --> int[Auth interceptor]
  int --> be[(Backend /api/v1)]
```

- The client is **generated from `docs/api/openapi.json`**; never hand-edited.
- The interceptor attaches the access token and, on 401, performs a **single** silent refresh, then logs out.
- Errors arrive as problem+json; the UI translates by `code`.

## UI system

- Tokens (colors, fonts, spacing) defined once as CSS variables; palette and fonts are listed in [frontend/AGENTS.md](../../frontend/AGENTS.md).
- Reference visuals: [mockups](../mockups/README.md).
- Mobile first; WCAG 2.2 AA ([NFR-020](../requirements/non-functional-requirements.md)).
- Strings in i18n files (Romanian).

## Build and delivery

Angular builds to static files served by nginx; the SPA calls the API under the same origin (`/api/v1`), which avoids CORS in production.
