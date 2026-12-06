# AGENTS.md (frontend)

Applies to everything under `frontend/`. Also read the root [AGENTS.md](../AGENTS.md).
Stack: **Angular** (latest stable), TypeScript strict, standalone components, signals, SCSS, generated API client. If the code differs, trust the code and update this file.

## Structure (feature-based)

```
frontend/src/app/
├── core/       # singletons: auth service, interceptors, guards, config, error handling
├── shared/     # reusable presentational components, pipes, directives, utils
├── layout/     # shell, header, footer, sidebar
└── features/
    ├── home/ about/ lessons/ faq/ reviews/   # public
    ├── auth/                                  # login, token refresh
    ├── student-area/                          # documents visible to the student
    ├── admin-area/                            # upload/scan, audience, review moderation
    └── meeting/                               # online session room
```

- **A feature never imports another feature.** Shared needs go to `shared/` or `core/`.
- Lazy-load each feature through its routes.
- Keep components small and single-purpose; split smart (container) from presentational components.

## Angular conventions

- Standalone components only (no NgModules), `ChangeDetectionStrategy.OnPush`.
- Use **signals** for local and derived state; RxJS where streams are natural (HTTP, events). Avoid manual subscriptions; use `async` pipe, `toSignal` or `takeUntilDestroyed`.
- New control-flow syntax (`@if`, `@for`) with `track`; `inject()` for DI.
- Typed reactive forms. Validation messages come from i18n files (Romanian).
- Strict TypeScript and strict templates. **No `any`.**

## API access

- Use the **generated client** (from `docs/api/openapi.json`). Never hand-edit generated code and never call `HttpClient` directly from components.
- Wrap the client in feature services; map DTOs to view models there.
- Auth interceptor attaches the access token and performs **one** silent refresh on 401, then logs out. Do not store tokens in `localStorage`.
- Handle problem+json errors by their `code` and show translated messages.
- Route guards by role (`student`, `admin`) are UX only; the backend is the source of truth.

## Design and UI

- Follow the mockups in `docs/mockups/`. Don't invent a different look without asking.
- Palette (define once as CSS variables, never hard-code hex in components): white `#FFFFFF`, emerald `#047857` (primary), dark emerald `#064E3B`, mint `#ECFDF5` (surfaces), mustard `#E3A918` (accent; text on it `#2A2100`).
- Fonts: Fraunces (headings), Inter (body).
- Mobile-first and responsive; students mostly use phones.
- **Accessibility is required**: semantic HTML, real `<button>`/`<a>`, labels for inputs, visible focus, keyboard navigation, contrast ≥ 4.5:1, `aria-label` on icon-only buttons.
- Contact buttons use `https://wa.me/<number>?text=<encoded template>` and `sms:<number>?body=<encoded template>`; templates come from configuration, not hard-coded.
- All UI text is Romanian, from i18n files.

## Testing

- Unit tests for services, guards, interceptors and non-trivial components.
- End-to-end (**Playwright**) for the main flows: login, student sees class + personal documents (and not others), admin publishes a document, leave a review.
- Test behavior and accessibility (queries by role/label), not implementation details.

## Code style

- ESLint + Prettier. Intent-revealing names, one responsibility per file, no dead code.
- No business or authorization rules duplicated from the backend beyond UX hints.
- No secrets or environment-specific URLs in source; use environment configuration.

## Commands (run from `frontend/`)

```bash
npm ci
npm start               # dev server
npm run lint
npm test                # unit tests
npm run build
npm run e2e             # Playwright (if configured)
```

Adjust to the real scripts if they differ, and keep this section accurate.
