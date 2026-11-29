# Auto Scroller for YouTube Shorts — Current State

**Current phase:** Post-launch maintenance — v2.0.1 audit, waiting on the user's rulings
**Build status:** working tree = v2.0.1; check passes; freeze report open (L-1)

_Last updated: 2026-11-29 04:05_

> **This file is the state of the APP, not the state of the session.** The test for
> every line: *if we are on 1.0.1, what does that entail?* Version, what is shipped
> where, what works, what is next. Nothing else.
>
> No session narrative (→ `docs/HANDOFF_LOG.md`), no ledger item's status (cite the
> ID), no phase list. Overwrite at `/end` after re-reading from disk; never append.

---

## 📍 NEXT ACTION

Get the user's rulings on the v2.0.1 audit (L-2 plan A, L-3 hidden-tab behaviour, L-4 plan B) and their two answers on the freeze (L-1), then build what they approve behind pause-points and ship it as 2.0.2.

## Shipped

| Version | Where | Notes |
|---|---|---|
| 2.0.0 | Chrome Web Store, live (approved 2026-07-18) | First public version |
| 2.0.1 | Uploaded to the Chrome Web Store for review 2026-07-18 | Voice false-positive fix + orphaned-script cleanup. Store status not checked since; probably live, unverified |

## Build status

- **Code:** the working tree is the 2.0.1 release; no code changes since. `node scripts/check.mjs` passes (2026-11-29).
- **Live behaviour (2026-11-29, today's YouTube):** Next-button skips, the end-of-video routine, and overlapping skips all play normally. The user reports some Shorts froze (picture stuck, sound playing) while it was installed; not reproduced (L-1).
- **Installed copies:** a copy was still running in the user's Chrome on 2026-11-29 although they had disabled it (L-1).

## Active blockers

None.

## Open loops

Open: L-1, L-2, L-3, L-4 — see `docs/SESSION_LEDGER.md`.
