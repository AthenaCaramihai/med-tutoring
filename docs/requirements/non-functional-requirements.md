# Non-functional requirements

Status: Draft. Targets are **initial and measurable**; adjust after the first measurements. Every NFR should become an automated check where possible.

## Security and privacy

| ID | Requirement | How verified |
|---|---|---|
| NFR-001 | A student can never read documents outside their audience | Automated negative tests on the access policy and API |
| NFR-002 | Authorization is enforced on the backend for every endpoint; deny by default | API tests per endpoint and role |
| NFR-003 | Passwords hashed with Argon2id; minimum length 12 | Unit test, config review |
| NFR-004 | Access token lifetime 10-15 minutes; refresh tokens rotated and revocable | Integration tests |
| NFR-005 | Transport over HTTPS only in production, HSTS enabled | Deployment check |
| NFR-006 | No secrets in the repository | Secret scanning in CI |
| NFR-007 | Personal data minimized, never logged; export and deletion of a student's data possible | Log review, manual test |
| NFR-008 | Students may be minors; processing follows GDPR | Documented in [security](../architecture/security.md) |

## Performance

| ID | Requirement | Target |
|---|---|---|
| NFR-010 | API response time for reads | p95 < 300 ms at expected load |
| NFR-011 | Public pages | Largest Contentful Paint < 2.5 s on mid-range mobile |
| NFR-012 | Expected load | Up to ~100 concurrent users; no horizontal scaling required |

## Accessibility and usability

| ID | Requirement | Target |
|---|---|---|
| NFR-020 | Accessibility | WCAG 2.2 AA; Lighthouse accessibility score >= 90 |
| NFR-021 | Responsive | Mobile-first; tested at 360 px and 1280 px widths |
| NFR-022 | Language | Romanian UI; all strings in i18n files |
| NFR-023 | Browsers | Latest two versions of Chrome, Safari, Firefox, Edge |

## Reliability and operations

| ID | Requirement | Target |
|---|---|---|
| NFR-030 | Database backup | Daily, 30-day retention, restore tested |
| NFR-031 | Recovery objectives | RPO 24 h, RTO 4 h |
| NFR-032 | Health checks | `/health` endpoint, container healthchecks |
| NFR-033 | Graceful degradation | If the meeting service is down, the rest of the site still works and shows a clear message |
| NFR-034 | Observability | Structured JSON logs with correlation ID; basic metrics |

## File handling

| ID | Requirement | Target |
|---|---|---|
| NFR-040 | Maximum upload size | 25 MB (configurable) |
| NFR-041 | Allowed types | PDF, PNG, JPEG, DOCX; validated server-side |
| NFR-042 | Storage | Private bucket; access only through authorized endpoints or short-lived links |

## Maintainability

| ID | Requirement | How verified |
|---|---|---|
| NFR-050 | Module boundaries respected (no cross-module imports) | import-linter in CI |
| NFR-051 | Domain and application layers framework-free | import-linter in CI |
| NFR-052 | Test coverage focus on domain and authorization | Coverage report; critical paths tested |
| NFR-053 | A fresh clone runs with `docker compose up` and a copied `.env` | CI smoke test |
| NFR-054 | Linting, formatting and type checks pass before merge | CI |
