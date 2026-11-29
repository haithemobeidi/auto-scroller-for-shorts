# Auto Scroller for YouTube Shorts — Session Ledger: open items that must not get lost

> **What this is:** the append-and-strike ledger for session-scoped open loops —
> queued tests, pre-release gates, riders, deferred decisions, watch items.
> Anything phrased like "next session," "before release," "rider," "queued," or
> "check later" gets a line HERE at the moment it's said.
>
> Not bugs (→ the bug doc), not features or ideas (→ the backlog), not status (→ the
> spine), not lessons to write up (→ `docs/LESSONS_QUEUE.md`), not standing facts or
> rulings already made (→ `DECISIONS.md` or CURRENT_STATE). Every line here rides in
> a session's start payload, and `/end` stops a wrap that leaves that payload over
> its limit — so what fails the worthiness test below is routed, not minted.
>
> **Rules** (rationale in the global `PROTOCOL.md`; design reasoning in the
> template's `DESIGN.md`):
>
> - **Append at the moment of queueing; strike at the moment of resolution.**
>   Never wait for `/end`. Long sessions get compacted, and compaction explicitly
>   drops intermediate reasoning — a minute-5 fact does not survive to an hour-4
>   wrap.
>
> - **THE FIRST LINE IS A SELF-CONTAINED TITLE.** This is the one authoring rule
>   that makes the rest work. Session start injects a MANIFEST — every open item's
>   first line, cut to ~110 characters — plus the full text of only the items the
>   NEXT ACTION cites. A future session decides whether to read an item from that
>   line alone, so it has to say what the loop IS. Lead with the headline; put the
>   analysis after.
>
> - **There is NO length cap on an item.** Items stay whole, here, forever. The old
>   600-character cap existed to protect the injection; the manifest protects it
>   now, so nothing needs to be shortened, summarized, or moved to a side file.
>   (A controlled study of progressive disclosure found one level of routing helps
>   and a second, deeper level *"never helps and sometimes breaks accuracy
>   outright"* — so: manifest line → whole item, and no third hop.)
>
> - **Worthiness — all four must hold for a line to earn an ID:** (1) an open loop
>   a future session must act on, with a concrete done-condition; (2) not tracked
>   elsewhere; (3) can't just be done now (under ~10 minutes ⇒ do it); (4) one ID
>   per loop — sub-facts ride the parent.
>
> - **An item that waits on the user's ruling starts its title with `DECIDE:`**
>   (`**DECIDE: voice on entry-edit — add it or not.**`). No session can close it by
>   working, so session start lists those first, as the user's calls.
>
> - **Closed lines MOVE; they are never deleted.** At `/end`, `[x]`/`[-]` lines
>   older than `ledger.move_closed_after_days` are appended to
>   `docs/SESSION_LEDGER_CLOSED.md` — which is never injected and can grow forever.
>   Deleting them breaks every citation that escaped into a commit subject, a
>   handoff entry or the spine: an ID that has escaped into an immutable reference
>   can never be reclaimed, only aliased. On one real project, pruning left 51 of
>   72 spine IDs pointing at nothing.
>
> - **Never rewrite this file. Never renumber. IDs are permanent and never reused.**
>   Lines are appended, or edited in place from `[ ]` to `[x]` (done — append
>   `→ DONE <date>: <one line>`) or `[-]` (dropped — append the reason).
>
> - Don't strike an open item you don't recognise — it may belong to a concurrent
>   session in this same checkout.
>
> - **IDs.** Single-track: `L-1, L-2, …`. **Multi-track:** each track mints with its
>   own prefix and its own counter — `D-1, M-1` — so two sessions can append at
>   once without colliding. The prefix says who WROTE it; a tag right after the ID
>   says who ACTS on it: `→mobile`, `→desktop`, `→desktop/mobile`. No tag = the
>   writer's track. A session loads only the items its own track acts on, so a tag
>   for every track puts a line in EVERY track's payload. **One owner:** a problem
>   on a shared path goes to `shared_owner` (protocol.json) or the track that will
>   fix it; work several tracks must each do names them. New items are never
>   tagged `→all` (the `/end` gate stops it — naming every track is allowed, and
>   has to be deliberate); a shared change nobody must act on is a stamped fact in
>   CURRENT_STATE, not an item. To hand items over:
>   `ledger-archive.py --retag <IDs> --to <track> --apply`.
>
> - **PARKED `[~]`:** an open loop no session can act on until a named event (a
>   lock lifting, a release). Add `→ PARKED <date> until <event>` on its own line
>   — `ledger-archive.py --park <IDs> --until "<event>" --apply` writes both.
>   Session start counts parked items by event instead of listing them; when the
>   event happens, unpark them (`--unpark`). A parked item the NEXT ACTION cites,
>   or a `DECIDE:` item, is still listed. One with no event stops the wrap.

<!-- Items start here. The first line is the title; continuation lines are body.

Single-track:
- [ ] L-1 (2026-09-08) BACKUP EXPORT HAS NEVER BEEN ROUND-TRIPPED ON A CLEAN INSTALL — done when export → import matches the manifest counts.
  Detail, findings, links, anything at any length go on continuation lines like
  this one. Only the first line is injected at session start.

- [x] L-1 (2026-09-08) BACKUP EXPORT HAS NEVER BEEN ROUND-TRIPPED … → DONE 2026-09-09: passed, counts matched
- [-] L-2 (2026-09-08) MIGRATE X TO Y → dropped 2026-09-10: superseded by Z

Multi-track:
- [ ] D-1 (2026-09-08) SYNC STATUS FLICKERS DURING A FULL COPY-UP — done when the hub mark reads "Backing up" once for the whole run.
- [ ] D-2 →mobile (2026-09-08) SERVER v134 IS LIVE WITH THE WIPE STAMP (migration 0030) — the phone must re-sync before testing wipe-aftermath copy.
- [ ] M-1 →desktop (2026-09-08) `Entry.milestone` IS NOW NULLABLE IN packages/core — rebuild core and re-run the drift guard before the next desktop commit.
- [~] D-3 (2026-09-08) **SIGN-OUT CONFIRM STEP ON THE DESKTOP** — waits for the redesign that replaces the account menu.
  → PARKED 2026-09-12 until the account-menu redesign is approved
-->

- [ ] L-1 (2026-11-29) **SOME SHORTS FREEZE (PICTURE STUCK, SOUND PLAYS) WITH THE EXTENSION ON — NOT YET REPRODUCED.** Done when the cause is confirmed and fixed, or ruled out as Chrome/YouTube itself.
  Reported by the user 2026-11-29; they disabled the extension the day before. Waiting on two answers from the user: (a) has any Short frozen since then; (b) when they froze, was the tab out of sight (in a game, another window) or being watched directly.
  Tested live 2026-11-29, measuring drawn frames with `requestVideoFrameCallback` against playback time: a normal Next-button skip, the extension's exact end-of-video routine (loop off, wait for `ended`, click Next), two clicks 30 ms apart, click + container scroll, click + ArrowDown. All played normally, no freeze, no slot/player desync.
  Suspects, unconfirmed: (1) Chrome disables the video track of MSE video in hidden tabs and keeps the audio (developer.chrome.com/blog/chrome-61-media-updates); plain YouTube only loops one Short in the background, while this extension keeps starting new ones there. Could not test: the automation cannot hide a tab. (2) The `loop` tug-of-war: the extension sets `video.loop = false` every tick and YouTube sets it back every ~0.5 s; the only thing the extension does to YouTube's player. (3) Two copies running: on 2026-11-29 a copy of the extension was active in Chrome (its CSS applied, `__ytasBridgeLoaded` set) although the user had disabled it; likely the unpacked copy beside the store one. The user is checking `chrome://extensions`.
  Plan A (L-2) removes suspect 2 either way; L-3 decides suspect 1.

- [ ] L-2 (2026-11-29) **DECIDE: AUDIT PLAN A — STOP TOUCHING YOUTUBE'S PLAYER.** Go or not. Done when the user rules, then built behind pause-points.
  Scope: (a) detect the end of a Short by watching `currentTime` against `duration` instead of turning `loop` off; (b) drop the `player-api` strategy and `content/bridge.js` (verified a no-op on Shorts 2026-11-29; it also loads on every youtube.com page); (c) make the fallback chain wait for a real result (URL change) before firing the next strategy, so a slow first skip cannot become a double skip (inferred from the code, not observed); (d) stop treating a manual drag of the progress bar from near the end back to the start as "finished" (the loop-wrap check in the tick fires on it). Then the user runs it for a few days to see if L-1 recurs. Ship as 2.0.2 with L-4 if approved.

- [ ] L-3 (2026-11-29) **DECIDE: WHEN THE TAB IS OUT OF SIGHT, KEEP AUTO-SKIPPING OR HOLD?** "Wait for video to finish" mode keeps advancing in a hidden tab today; timer mode already holds.
  Keep = listen-only scrolling while gaming with the browser covered. Hold = rules out L-1's suspect 1 entirely, but the extension does nothing while the tab is hidden. User's call.

- [ ] L-4 (2026-11-29) **DECIDE: AUDIT PLAN B — THE VISIBLE FIXES.** Go or not, and is "W skips any time" OK. Mock the badges and popup first (mock-first rule).
  (a) The countdown badge (fixed, top 16 px / right 16 px, z-index 999999) sits on YouTube's profile-picture button and the mic badge (top/left 16 px) on the menu button, measured 2026-11-29; clicking the profile picture stops auto-scroll. Move both below the 56 px top bar. (b) Grey out the interval slider and Randomize while "Wait for video to finish" is on (the default); today they look live and do nothing. (c) The popup shows "Listening" even when the mic is blocked or the tab is not on Shorts. (d) W skips only while auto-scroll is on; the popup's Skip button and voice work any time.
