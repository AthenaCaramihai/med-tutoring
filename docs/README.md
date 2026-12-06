# Documentation

Docs-as-code: everything here is Markdown, versioned with the code, reviewed in PRs. Diagrams are **Mermaid** (rendered by GitHub and by VS Code's Markdown preview), so they stay diffable and never go stale as images.

## Where to look

| Question | Folder | Start with |
|---|---|---|
| **What** must the product do, and for whom? | [requirements/](requirements/) | [project-overview](requirements/project-overview.md) |
| **How** is it built and how do the parts talk? | [architecture/](architecture/) | [system-overview](architecture/system-overview.md) |
| **Why** did we choose X over Y? | [decisions/](decisions/) | [index](decisions/README.md) |
| What does the **API** look like? | [api/](api/) | [README](api/README.md) |
| What should the **UI** look like? | [mockups/](mockups/) | [README](mockups/README.md) |

## Reading order for a newcomer (human or AI)

1. [requirements/project-overview.md](requirements/project-overview.md)
2. [requirements/glossary.md](requirements/glossary.md) (the ubiquitous language used in code)
3. [requirements/user-roles-and-permissions.md](requirements/user-roles-and-permissions.md)
4. [architecture/system-overview.md](architecture/system-overview.md)
5. [decisions/](decisions/) (skim titles and statuses)

## Rules

- **Source of truth**: docs here are the source of truth; `AGENTS.md` files only summarize and link to them. If you change behavior or architecture, update the docs in the same PR.
- **Single place per fact**: link instead of copying.
- **Diagrams in Mermaid**, no binary diagram files. Exported images (only for mockups) go in `mockups/`.
- **IDs are stable**: requirements `FR-xxx` / `NFR-xxx`, decisions `NNNN`. Never renumber; deprecate instead.
- Keep each file short and focused. Prefer tables and diagrams over prose.
- Mark unknowns explicitly in an **Open questions** section rather than guessing.

## Status legend

`Draft` (being written) · `Proposed` (needs confirmation) · `Accepted` (agreed, implement it) · `Superseded` (replaced, see link)
