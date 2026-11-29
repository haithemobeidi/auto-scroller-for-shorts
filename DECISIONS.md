# Auto Scroller for YouTube Shorts — Decisions

Append-only log of architectural and process decisions with rationale. Newest at the bottom. Never rewrite a past entry — supersede it with a new one that names what it replaces. Read on demand (the project file links here); not auto-loaded.

Entry shape: **Decision** (what) / **Why** (the evidence or the incident) / **How to apply** (what a future session does differently). Date every entry.

The entries dated before 2026-11-29 were carried over from the old `HANDOFF.md` and `PUBLISHING.md` when the protocol was adopted (both are in git history at `3899e57`).

---

## 2026-07-17 — Name: "Auto Scroller for YouTube Shorts"

**Decision:** Renamed from "YouTube Shorts Auto Scroller".

**Why:** Chrome Web Store branding policy disallows a name that leads with someone else's trademark; "for X" phrasing is accepted.

**How to apply:** Any new name, tagline or listing title keeps YouTube after "for".

## 2026-07-17 — Keep `activeTab` + `scripting` permissions

**Decision:** Keep both, even though they widen the permission warning.

**Why:** They exist only so the popup can re-inject the content scripts into a YouTube tab that was already open when the extension was installed or updated. Dropping them trades a smaller warning for "reload your YouTube tab" support questions.

**How to apply:** The justification text is in `PUBLISHING.md` and `PRIVACY.md`; keep it in step with the code.

## 2026-07-17 — A public GitHub repo hosts the privacy policy

**Decision:** The repo is public so `PRIVACY.md` has a stable public URL for the store's Privacy Practices tab. Contact for privacy questions is GitHub Issues, not email.

**Why:** The optional mic feature makes a privacy policy mandatory, and the user chose not to publish an email address.

**How to apply:** Never move or rename `PRIVACY.md`. Treat everything committed as public.

## 2026-07-17 — Ship free, with a Ko-fi tip link

**Decision:** No paid tier. A Ko-fi link in the popup footer is the only monetisation.

**Why:** The Chrome Web Store dropped its own payments in 2021, so a paid tier (for example, paid voice control) means a third-party processor plus a licence check: real engineering for unproven demand.

**How to apply:** Revisit only if real installs and reviews show demand.

## 2026-07-17 — Voice control acts only on short standalone commands

**Decision:** Skip words are `next`, `skip`, `scroll`, `swipe`; only the top recognition guess is checked; utterances over two words are ignored, and an interim (not final) guess must be a single word.

**Why:** The mic hears the video through the speakers, so the video's own dialogue kept triggering skips. Phonetic near-matches (`nex`, `neck`, `text`, `mix`) collided with ordinary speech. Confirmed working live by the user on 2026-07-17.

**How to apply:** Loosening any of these brings the false skips back; test with real speakers before changing.

## 2026-07-17 — An orphaned content script tears itself down

**Decision:** The content script checks `chrome.runtime.id` on every tick and in the voice restart loop, and shuts down (badge removed, mic released) once it is gone.

**Why:** After the extension is reloaded or auto-updated, the old script in an open tab keeps running with dead listeners: the badge stayed on screen and the mic stayed hot while the popup said Off.

**How to apply:** Any new long-running loop or listener needs the same check.

## 2026-11-29 — Bootstrapped from claude-project-template

**Decision:** Adopt the session protocol (global work style + protocol from the Knowledge Base; per-project settings in `.claude/protocol.json`; hook-enforced codebase index; moment-of-event ledger), on document shape v2 from the start. The old `HANDOFF.md` was folded into these docs and removed.

**Why:** Re-deriving these per project was wasted ceremony, and copies drift. The template's documents already ship in the v2 shape, so there was nothing to migrate.

**How to apply:** Project differences go in `CLAUDE.md` (rules, pointers, explicit overrides) and `protocol.json` (scripts' settings). The scripts stay byte-identical to the template; `check-template-drift.py` reports when they are behind.

## 2026-11-29 — Session docs are public

**Decision:** The protocol's documents (state, handoff log, ledger, lessons queue, this file) are committed to the public repo. The user's call.

**Why:** Keeping them in git keeps both machines in sync and lets the protocol's guards track them; making the repo private would force a new home for the privacy policy and a store-listing change.

**How to apply:** No personal details in any committed doc: no names, emails, account details, or other apps of the user's. Private context goes in harness memory instead.

## 2026-11-29 — Standing authorisation for session-end git push

**Decision:** `/end` and mini-wraps may `git push` without asking. Force pushes still require per-instance confirmation.

**Why:** The user works on two machines, and the next session's start reads state from the remote.

**How to apply:** `push_policy: "standing"` in `.claude/protocol.json`. If a push is rejected, report and stop; never retry destructively.

## 2026-11-29 — The pre-commit check is `scripts/check.mjs`

**Decision:** `check_command` runs `node scripts/check.mjs`: the manifest parses, every file it references exists, and every shipped `.js` file passes `node --check`.

**Why:** There is no build step, so nothing else would catch a half-edited file or a script removed without updating the manifest before it ships. Verified 2026-11-29 to fail on both.

**How to apply:** A new shipped folder of scripts gets added to its list.
