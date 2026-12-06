# User roles and permissions

Status: Draft. Authoritative source for authorization policies (see [security](../architecture/security.md)).

## Roles

- **Guest**: not authenticated.
- **Student**: authenticated, has a **grade**.
- **Admin**: the tutor.

The `admin` role can **never** be granted through public sign-up. Admin accounts are created through a controlled script or migration.

## Permission matrix

`Y` allowed · `N` denied · `Own` only own resources · `Grade` only resources addressed to own grade or to self

| Capability | Guest | Student | Admin |
|---|---|---|---|
| View public pages (about, lessons, FAQ) | Y | Y | Y |
| View approved reviews | Y | Y | Y |
| Use WhatsApp/SMS contact buttons | Y | Y | Y |
| Log in / refresh / log out | Y | Y | Y |
| Submit a review | N | Y | Y |
| Edit or delete own review | N | Own | Y |
| Approve or hide any review | N | N | Y |
| List and download documents | N | Grade | Y |
| Upload or scan a document | N | N | Y |
| Choose or change a document's audience | N | N | Y |
| Delete a document | N | N | Y |
| Create, deactivate or edit student accounts | N | N | Y |
| Change own password | N | Y | Y |
| Join a tutoring session | N | Grade | Y |
| Create or end a tutoring session | N | N | Y |
| Edit public content (lessons, FAQ, about, templates) | N | N | Y |

## Document access rule (critical)

A student may read a document **if and only if** at least one of its audiences is:
- their **grade**, or
- **that student** individually.

Everything else is denied, including documents of other grades and of other students. Admin may read all documents. This rule has dedicated negative tests in the backend.

## Account lifecycle

1. Admin creates a student account (name, email, grade) and sends an invitation or a temporary password.
2. Student sets a password at first login.
3. Admin can deactivate a student; refresh tokens are revoked immediately.
4. Admin can export or delete a student's data on request (GDPR).
