# 0008: WhatsApp and SMS through deep links

- Status: Accepted
- Date: 2026-12-06
- Deciders: Project owner
- Related: FR-002, [integrations](../architecture/integrations.md)

## Context

Visitors should contact the tutor in one tap with a ready-made message. A messaging API would add cost, approval processes and personal data processing.

## Options considered

1. **Deep links**: `wa.me` for WhatsApp, `sms:` for SMS, opened on the visitor's device.
2. **WhatsApp Business API / SMS gateway** (Twilio and similar), sent from the server.
3. **Contact form** stored in the database.

## Decision

Use **deep links** with configurable number and message templates. No server-side messaging.

## Consequences

### Positive
- Zero cost, no third-party processing of visitor data, works offline from the server's point of view.
- Very simple to build and maintain.

### Negative / trade-offs
- The site cannot confirm that a message was sent.
- `sms:` behavior differs slightly between devices; on desktops it may do nothing.
- No automation (reminders, notifications) from the server.

### Follow-ups
- If automated notifications are needed later (reminders), write a new ADR for a messaging provider.

## Revisit when

Automated messages or message tracking become a requirement.
