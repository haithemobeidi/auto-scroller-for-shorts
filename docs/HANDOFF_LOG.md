# Auto Scroller for YouTube Shorts — Handoff Log

Append-only. Newest at the bottom. One entry per session.

**Only the newest entry (per track) is ever injected at session start**, which is why
there is no length cap: it is read once, by the session that needs it, and then it is
history. Older entries stay here forever at zero cost. Never edit a past entry.

## Why this shape

It is [I-PASS](https://doi.org/10.1056/NEJMsa1405556), the handoff bundle from the
multicenter trial that cut medical errors 23% and preventable adverse events 30%
across 10,740 admissions — **with no increase in handoff duration**. Its five
elements were chosen because pilot observers found those were the ones most often
missing from real handoffs: illness severity, contingency planning, and receiver
read-back.

The two that a software handoff usually lacks are the last two: **If it fails** and
**Confirm**. A next session that only knows the happy path stalls the moment it
doesn't happen.

Keep it to the delta. A 2026 meta-analysis of 1,590 handovers found errors in ~88%,
with omission the most common — and named *excessive non-essential information* among
the leading contributing factors. Long narrative causes the loss it looks like it
prevents. Do not re-summarize the project; the reader has `CURRENT_STATE.md`.

---

## Format

```
## YYYY-MM-DD HH:MM | <track> | <Phase/Block or area>
**Status:** green | yellow | red — <what was verified, on what, when>
**Changed:** <the delta this session, short>
**Next:** <the first move, with enough context to make it>
**If it fails:** <the contingency — what to try, or what it would mean>
**Confirm:** <the one thing the next session must restate before starting>
```

- **Status** is one word first, so the receiver knows the severity before the detail.
- **Changed** is the delta only. Not the project, not last week.
- **Next** must be actionable without reading anything else. Cite ledger IDs — the
  start hook expands the ones `CURRENT_STATE`'s NEXT ACTION names.
- **If it fails** is the element most often missing and the cheapest to write.
- **Confirm** is the read-back: what the next session states back before starting.
  If it cannot be stated from this entry, the entry is not finished.

Single-track repos drop the `<track>` field. A post-`/end` mini-wrap appends an entry
covering **only** the delta since the previous one.

---

<!-- Entries appended by /end. Never edit past entries. -->

## 2026-11-29 04:05 | v2.0.1 audit + protocol bootstrap
**Status:** yellow — no code changed; `node scripts/check.mjs` passes; live YouTube tests 2026-11-29 found no freeze, but the user's freeze report (L-1) is unexplained.
**Changed:** Audited the whole extension and tested it against today's YouTube Shorts in a live tab: findings are L-1 to L-4, and the verified YouTube DOM facts are in `CLAUDE.md`. Adopted the session protocol (v2 shape): `CLAUDE.md`, `DECISIONS.md` and `docs/`; the old `HANDOFF.md` was folded into them and removed (git history at `3899e57`). Added `scripts/check.mjs` as the check command. Push is standing; the session docs are public (user's calls, in `DECISIONS.md`).
**Next:** Ask for the rulings in L-2, L-3, L-4 and the two answers in L-1 (has it frozen since being disabled; was the tab out of sight when it froze), plus what the user found in `chrome://extensions` (a second copy?). If plan A is approved, declare pause-points before writing code; A touches only `content/content.js`, `content/bridge.js` (deleted) and `manifest.json`.
**If it fails:** If the user says Shorts still freeze with every copy of the extension off, L-1 is Chrome or YouTube: close it, and L-3 loses its main reason to hold. If they cannot say, ship plan A anyway (it removes the one thing the extension does to YouTube's player) and watch for a recurrence.
**Confirm:** No extension code has changed since 2.0.1, and nothing in L-2 to L-4 may be built before the user rules on it.
