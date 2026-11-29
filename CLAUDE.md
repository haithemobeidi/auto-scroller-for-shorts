# Auto Scroller for YouTube Shorts — Project file

> A Chrome extension that moves to the next YouTube Short for you: when the video ends, on a timer, or when you say "skip" or press a key.

**This file augments the global rules** (the work style, loaded from the Knowledge Base into every session, and the session protocol, which this project's start hook delivers). It holds ONLY what is different about this app. Keep it under ~150 lines. Before adding a line, apply the three tests:

1. **Does it contradict a global rule?** Then it goes in *Overrides*, naming the rule and the reason — nowhere else.
2. **Is it actionable?** A trigger and an action ("when X, do Y"). "Make it feel premium" is not a rule.
3. **Is it specific to this app?** A rule that would be true in another app belongs in the global work style or the Knowledge Base, not here.

Everything the scripts need (check command, push policy, skip paths, ledger caps, tracks) lives in `.claude/protocol.json`, not here.

---

## What this is

A Manifest V3 Chrome extension, published free on the Chrome Web Store with a Ko-fi tip link in the popup. It is for people watching Shorts hands-free (the original use: on a second screen while gaming). It collects no data and makes no network requests; the optional voice control uses Chrome's built-in speech recognition. Why each choice was made: `DECISIONS.md`. There is no `ROADMAP.md`; work is driven from the ledger.

## Locked stack

| Area | Choice |
|---|---|
| Platform | Chrome extension, Manifest V3, `minimum_chrome_version` 111 |
| Code | Plain JavaScript, HTML, CSS. No build step, no dependencies, no framework |
| Data | `chrome.storage.local` only (settings + on/off). Nothing leaves the browser |
| Voice | Web Speech API (`webkitSpeechRecognition`), off by default |
| Asset generators | Python 3 + Pillow (`scripts/make_icons.py`, `scripts/make_screenshot.py`) |

**Stack-specific quality rules:**
- No third-party libraries, remote code, analytics or `fetch`: the store review and the privacy policy both promise this.
- A new permission or host match needs a written justification in `PRIVACY.md` and in the store listing, in the same change.
- A comment that states a YouTube DOM fact carries the date it was verified on the live page.

## Where the code is

| Path | What it is |
|---|---|
| `manifest.json` | MV3 manifest. Version number = the store version |
| `content/content.js` | All the logic, in the isolated world: settings sync, auto-advance, hotkeys, overlay, voice |
| `content/bridge.js` | MAIN-world helper that calls YouTube's player API |
| `content/content.css` | On-page badges |
| `popup/` | Toolbar popup |
| `icons/`, `store-assets/` | Generated images (from `scripts/`) |
| `scripts/check.mjs` | The pre-commit check (`check_command`) |
| `dist/` | Store upload zips. Ignored by git, rebuilt per release |

## How to run and test

- **Load it:** `chrome://extensions` → Developer mode → Load unpacked → this folder. After an edit, the user clicks the reload arrow on the extension card and refreshes the YouTube tab. The user does the loading; Claude never touches `chrome://` pages.
- **Check:** `node scripts/check.mjs` (manifest parses, every file it names exists, every shipped `.js` parses). There are no automated tests.
- **Live inspection:** Claude can open a fresh tab with Claude in Chrome and read the Shorts page with JavaScript. It cannot put a tab in the background, and cannot see or drive the Chrome Web Store pages (Chrome blocks automation there).

## Releasing

1. Bump `version` in `manifest.json` (the store rejects a re-used version).
2. Build the zip from the repo root (PowerShell): `Compress-Archive -Force -Path manifest.json, icons, content, popup -DestinationPath dist/auto-scroller-for-shorts-<version>.zip`. `manifest.json` must sit at the zip root.
3. The user uploads it on the Developer Console's Package tab and resubmits. Never upload over a version that is still in review.

## Project rules

- **When debugging live behaviour** → first confirm which copy of the extension is running. A store copy and an unpacked copy can both be installed, each with its own settings; on 2026-11-29 a copy was still running in Chrome while the user believed it was disabled.
- **When a change touches the mic, permissions, or what is stored** → update `PRIVACY.md` in the same commit. Its GitHub URL is in the store listing: never move or rename the file.
- **When something stops advancing** → re-verify the YouTube facts below on the live page before changing code, and update their date.
- **When testing on live YouTube** → work in a fresh tab. The user may be watching it, so say before anything plays sound or switches tabs.

## YouTube Shorts facts (verified on the live page 2026-11-29)

- One `<video>` element inside `#shorts-player` is reused for every Short; its `blob:` src changes per Short.
- `#shorts-inner-container` holds a sliding window of nine `.reel-video-in-sequence-new` slots; only the active one holds the player, the rest show a still thumbnail.
- The Next button (`#navigation-button-down button`, aria-label "Next video") changes the URL and the video in about 0.25 s; `yt-navigate-finish` fires on each Short.
- `player.nextVideo()` does nothing on Shorts. A synthetic ArrowDown keydown and a scroll of `#shorts-container` both advance.
- YouTube sets `video.loop = true` again about every 0.5 s after anything turns it off.

## Overrides of global rules

| Global rule | Override here | Why | Since |
|---|---|---|---|
| Push per policy = ask | Session-end push pre-authorised (`push_policy: standing`) | The user works on two machines; recorded in `DECISIONS.md` | 2026-11-29 |

## Where things live

| Thing | Where |
|---|---|
| Privacy policy (public, linked from the store) | `PRIVACY.md` → github.com/haithemobeidi/auto-scroller-for-shorts/blob/main/PRIVACY.md |
| v2.0.0 security review + store-listing text | `PUBLISHING.md` (historical; the listing itself is edited only in the Developer Console) |
| Public repo | github.com/haithemobeidi/auto-scroller-for-shorts. **Everything committed is public**: no personal details in any doc |

## Navigation docs — read on demand, never auto-load

| Doc | Read when |
|---|---|
| `docs/CODEBASE_INDEX.md` — one line per file | Locating something. "Does X exist?" → index first, then grep. |

## Subagents — read-only by design

`.claude/agents/` ships `planner` (plan with pause-points before non-trivial work), `reviewer` (independent diff review before committing), `explorer` (adjacent "how does X work / does Y exist" questions without derailing). All read-only; the main session makes every edit.
