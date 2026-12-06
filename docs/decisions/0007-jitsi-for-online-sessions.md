# 0007: Jitsi Meet for online sessions

- Status: Proposed
- Date: 2026-12-06
- Deciders: Project owner
- Related: [integrations](../architecture/integrations.md), FR-030, FR-031

## Context

The tutor wants online lessons inside the site, "like a Zoom meeting". Building video conferencing from scratch (WebRTC signalling, TURN, scaling) is out of scope.

## Decision drivers

- Embeddable in the Angular app.
- Free or low cost, self-hostable for privacy of minors.
- Token-based access controlled by our backend.

## Options considered

1. **Jitsi Meet** (self-hosted, iframe API, JWT auth).
2. **LiveKit** (self-hosted or cloud, SDK-based UI).
3. **Zoom Meeting SDK** or similar commercial SDK.
4. **Public meeting links** (Meet, Zoom) opened in a new tab.
5. **Custom WebRTC**.

## Decision

Start with **Jitsi Meet**, self-hosted in Docker, embedded with the iframe API and **JWT room tokens issued by the backend**. Keep the integration behind a small `MeetingProvider` port so LiveKit can replace it.

## Consequences

### Positive
- Fastest path to a working embedded room, including screen sharing and chat.
- Backend controls who can enter a room.

### Negative / trade-offs
- Self-hosting Jitsi needs a public IP, UDP ports and extra resources; quality depends on the server.
- Less UI customization than an SDK-based solution such as LiveKit.
- Shared whiteboard may need an extra component.

### Follow-ups
- Prototype early; if self-hosting is too heavy, fall back to a public Jitsi instance or external links for the first release.

## Revisit when

Server load, UI customization or recording needs outgrow Jitsi.
