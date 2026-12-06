# AGENTS.md (root)

Rules that apply to the whole repository. Each area has its own, more specific file:
**[backend/AGENTS.md](backend/AGENTS.md)**, **[frontend/AGENTS.md](frontend/AGENTS.md)**, **[infrastructure/AGENTS.md](infrastructure/AGENTS.md)**.
When you work inside a folder, follow its AGENTS.md **and** this file. If they conflict, the more specific file wins; if a rule here conflicts with a user request, say so and ask.

## Project

med-tutoring is a website for a private chemistry tutor whose students mostly prepare for **medical school admission** in Romania.

- Public pages: About me / how I work, Lessons (description only: inorganic and organic chemistry, by grade), FAQ, Reviews (stars + comments).
- WhatsApp and SMS buttons open the app with a predefined message (`wa.me` and `sms:` links, no third-party API).
- Auth with two roles: **student** and **admin** (the tutor).
- Admin uploads or scans documents and publishes them to a **grade/class** or to **one student**. Students see only what is addressed to their class or to them.
- Online tutoring sessions embedded in the site (Jitsi Meet or LiveKit, never custom WebRTC).
- Later: ML features (OCR on scans, document search, practice questions).
- The owner is also learning Docker, Angular and machine learning: prefer clear, idiomatic code and briefly explain non-obvious choices.

## Language

- **UI copy: Romanian.** Code, comments, identifiers, commits, docs: **English**.
- User-facing strings live in i18n files, never hard-coded in components or services.

## Architecture in one glance

Modular Monolith + Clean Architecture + DDD, feature-based. REST API, JWT + refresh tokens, RBAC + resource-based authorization, PostgreSQL, Docker Compose. Details and rules are in `backend/AGENTS.md` and `frontend/AGENTS.md`. The reasoning lives in `docs/architecture/` and `docs/decisions/` (ADRs).

## Repository map

```
backend/          modular monolith API            -> backend/AGENTS.md
frontend/         Angular app                     -> frontend/AGENTS.md
infrastructure/   docker/, nginx/, scripts/       -> infrastructure/AGENTS.md
docs/             requirements/, architecture/, api/, decisions/, mockups/
ai/               decisions/, prompts/, workflows/ (AI-assisted work, reusable prompts)
docker-compose.yml, README.md
```

Before a feature: read the matching file in `docs/requirements/`, the relevant ADRs in `docs/decisions/`, and the mockups in `docs/mockups/`. Don't invent requirements: ask.

## Commands

```bash
docker compose up -d --build     # full local stack
docker compose logs -f backend
docker compose down              # add -v only to wipe data on purpose
```

Area-specific commands (tests, lint, migrations, generators) are in each area's AGENTS.md. Run lint, type checks and tests for what you touched **before** saying you are done.

## Security and privacy (applies everywhere)

- Students may be **minors**. Treat personal data under GDPR: collect the minimum, never log personal data or document contents, support export and deletion.
- **Never commit** secrets, `.env` files, keys, tokens or real student data. Keep `.env.example` current.
- Authorization is enforced on the backend, deny by default. Hiding a button in the UI is not security.
- Documents are never served from a public path.
- Don't disable security checks, linters or tests to make something pass.

## Git

- Conventional Commits: `feat(documents): publish to class`, `fix(auth): rotate refresh token`.
- Small, focused commits and PRs on feature branches. Reference the requirement or ADR in the PR.
- Never force-push or rewrite shared history without being asked.

## How to work (agents)

1. Read this file, the nearest AGENTS.md, the relevant docs and the existing code first. Match existing patterns.
2. For non-trivial work, outline the plan and files to touch, then implement in small steps.
3. Stay in scope. No unrelated refactors, renamed public APIs, major upgrades or infra changes unless asked.
4. **Ask before** irreversible or broad actions: deleting data/files, rewriting applied migrations, changing auth, adding dependencies, changing architecture.
5. Don't invent facts for public pages (prices, results, reviews, credentials). Use clearly marked placeholders like `[NUME]`.
6. Record significant decisions as an ADR in `docs/decisions/NNNN-title.md`. Reusable prompts and workflows go in `ai/prompts/` and `ai/workflows/`.

## Definition of done

- Follows the layer and module rules of its area.
- Tests added or updated and passing; lint, type and architecture checks pass.
- Migrations included; OpenAPI exported to `docs/api/` if the API changed.
- UI is Romanian, responsive and accessible.
- Docs/ADR and the relevant AGENTS.md updated if behavior, commands or structure changed.

## Keeping these files healthy

Keep each AGENTS.md short (aim for under ~150 lines; move explanations to `docs/`). Don't repeat rules that live in another file. When commands, structure or conventions change, update the file in the same change.
