# Lessons queue — transferable lessons waiting to be written up

Lessons flagged `*kbdoc` that have not been written into the Knowledge Base yet.
One entry per lesson, appended at the moment it is flagged or at `/end` Step 1f;
the first line says what the lesson is, anything worth keeping for the write-up
goes on continuation lines. When the article is written, delete the entry: the
KB article is the record (`/end` Step 4c).

Never loaded at session start, so it costs nothing and may grow. Lessons do NOT
take ledger IDs: the ledger is for open loops a session must act on, and the
wrap writes them itself (`/end` Step 4c).

<!-- Entries start here.

- [ ] (2026-11-12, desktop) pnpm swallows one `--` when passing arguments through to a script.
  What was tried, what the cause turned out to be, where the evidence is.
-->

- [ ] (2026-11-29) Catch "frozen picture, sound still playing" from script: count `requestVideoFrameCallback` callbacks over a window and compare with how far `currentTime` moved.
  A playing 60 fps Short gave ~91 callbacks in 1.5 s; a frozen picture would give ~0 while `currentTime` still advances. Lets a session test video health on a live page without eyeballing screenshots. Verified on YouTube Shorts in Chrome.
- [ ] (2026-11-29) A "disabled" Chrome extension can still be running as a second installed copy (store + unpacked), each with its own storage.
  On this project a copy was live on YouTube (its CSS applied, its MAIN-world flag set) while the user believed it was off. Check for the extension's own markers on the page before debugging live behaviour.
