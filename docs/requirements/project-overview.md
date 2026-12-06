# Project overview

Status: Draft

## Purpose

med-tutoring is a website that promotes a private chemistry tutor and gives her students a private area with study materials and online lessons. Most students are preparing for **admission to medical school** in Romania.

## Problem

- Prospective students need to quickly understand who the tutor is, how she works and how to contact her.
- Study materials are sent today through ad-hoc channels, with no way to target a whole grade or a single student in a controlled way.
- Online lessons need a simple link-free entry point instead of external meeting invitations.

## Goals

1. A trustworthy public presence: about, working method, lessons, FAQ, reviews.
2. One-tap contact through WhatsApp and SMS with a predefined message.
3. A private area where the tutor publishes documents **per grade** or **per student**, and each student sees only what is theirs.
4. Online tutoring sessions started from the site.
5. A codebase that is simple to maintain and a good platform for learning Docker, Angular and machine learning.

## Non-goals (for now)

- Online payments, invoicing or subscriptions.
- Multi-tutor marketplace (the model assumes **one** tutor/admin).
- Native mobile apps (responsive web only).
- Custom video conferencing (an existing solution is embedded).
- Public self-registration of students (accounts are created by the admin).

## Users

| Role | Description |
|---|---|
| Guest | Anyone visiting the public site, often a prospective student or a parent |
| Student | Registered student, belongs to a grade (9-12) |
| Admin | The tutor; the only privileged user |

Details: [user-roles-and-permissions.md](user-roles-and-permissions.md).

## Scope at a glance

| Area | Included |
|---|---|
| Public site | About, working method, lessons (description only), FAQ, reviews, contact buttons |
| Authentication | Student and admin login, refresh, logout |
| Documents | Upload, scan with phone camera, publish to grade or student, download |
| Sessions | Online lesson room inside the site |
| Reviews | Stars and comment from authenticated students, moderated by admin |

## Success criteria (initial)

- A prospective student can reach WhatsApp with a prefilled message in **at most 2 taps** from any public page.
- An admin can publish a document to a grade in **under 1 minute**.
- A student can **never** open a document that is not addressed to their grade or to them (verified by automated tests).

## Open questions

- Is there a separate group for **graduates preparing for admission** (not currently in a grade), or are they treated as grade 12?
- Should students be able to submit homework, or is the area read-only for them?
- Languages: Romanian only, or also English?
- Which meeting tool is preferred long term (see [ADR 0007](../decisions/0007-jitsi-for-online-sessions.md))?
