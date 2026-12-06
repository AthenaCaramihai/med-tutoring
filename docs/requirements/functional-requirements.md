# Functional requirements

Status: Draft. Priority: **M**ust, **S**hould, **C**ould. Acceptance criteria use Given / When / Then. Each requirement maps to a module (see [backend architecture](../architecture/backend-architecture.md)) and to a mockup (see [mockups](../mockups/README.md)).

## Public site

### FR-001 Public pages (M) `lessons`
As a guest, I want to read about the tutor, her working method, the lessons and the FAQ, so that I can decide to contact her.
- Given I am not logged in, when I open Home, Lessons or FAQ, then I see the content without any redirect.
- Lessons describe inorganic and organic chemistry and can be filtered by grade and by admission preparation.

### FR-002 Contact through WhatsApp and SMS (M) `contact`
As a guest, I want to message the tutor with one tap using a ready-made message.
- When I tap WhatsApp, then `https://wa.me/<number>?text=<template>` opens with the template pre-filled.
- When I tap SMS, then `sms:<number>?body=<template>` opens with the template pre-filled.
- The number and templates are configurable by the admin and are not hard-coded.

### FR-003 View reviews (M) `reviews`
- Given reviews exist, when I open Reviews, then I see only **approved** reviews with stars, comment, first name and grade.
- The average rating and count are shown.

## Authentication

### FR-010 Student login (M) `identity`
- Given valid credentials, when I log in, then I reach my student area.
- Given invalid credentials, then I see a generic error that does not reveal whether the email exists.
- After repeated failures the endpoint is rate-limited.

### FR-011 Admin login (M) `identity`
- Admin uses the same login with a different role and lands in the admin area.
- A student can never open admin pages or call admin endpoints.

### FR-012 Session continuity and logout (M) `identity`
- When my access token expires, then the app renews it silently once; if renewal fails I am logged out.
- When I log out, then my refresh token is revoked.

### FR-013 Student account management (M) `identity`
- Admin can create, edit, deactivate and reactivate students and set their grade.
- A deactivated student cannot log in and their sessions end.

## Documents

### FR-020 Upload a document (M) `documents`
- Admin can upload PDF, image or DOCX up to the configured size (see [NFR-040](non-functional-requirements.md)).
- Files with a disallowed type or size are rejected with a clear error.

### FR-021 Scan a document (S) `documents`
- On a phone, admin can capture a page with the camera and upload it as an image or PDF.

### FR-022 Choose the audience (M) `documents`
- Admin publishes a document to **one or more grades** or to **one student**.
- A document must have at least one audience before it is visible.

### FR-023 Student sees the right documents (M) `documents`
- Given a student in grade 12, when they open Documents, then they see documents addressed to grade 12 plus documents addressed to them personally, and nothing else.
- Personal documents are visually marked.
- A direct request for a document outside the student's audience returns **404** (not 403, to avoid leaking existence).

### FR-024 Download securely (M) `documents`
- Downloads go through an authorized endpoint or a short-lived link; files are never reachable by a public URL.

### FR-025 Manage documents (M) `documents`
- Admin can list, search by title, change audience and delete documents.

### FR-026 Search and OCR (C) `documents`
- Later: extract text from scans so documents can be searched.

## Online sessions

### FR-030 Join an online session (M) `sessions`
- Given a session is open for my grade or for me, when I click Join, then I enter the embedded room.
- A student not addressed by the session cannot obtain a room token.

### FR-031 Run a session (M) `sessions`
- Admin can create a session for a grade or a student, open and end it.
- The room offers video, microphone, screen sharing and chat.

### FR-032 Whiteboard (C) `sessions`
- Shared whiteboard during the session.

## Reviews

### FR-040 Submit a review (M) `reviews`
- Given I am a logged-in student, when I submit 1-5 stars and an optional comment, then it is saved as **pending**.
- A student can have at most one review (editing resets it to pending).

### FR-041 Moderate reviews (M) `reviews`
- Admin sees pending reviews and can approve or hide them; only approved reviews are public.

## Content management

### FR-050 Edit public content (S) `lessons`, `contact`
- Admin can edit lesson descriptions, FAQ items and contact templates without a deployment.

## Traceability

| Requirement | Mockup screen | Module |
|---|---|---|
| FR-001, FR-002 | Home, Lessons | lessons, contact |
| FR-003, FR-040, FR-041 | Reviews, Admin | reviews |
| FR-010 to FR-013 | Login, Admin | identity |
| FR-020 to FR-026 | Admin (documents), Student (documents) | documents |
| FR-030 to FR-032 | Online room | sessions |
