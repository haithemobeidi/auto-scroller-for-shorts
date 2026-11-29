#!/usr/bin/env python3
"""
SessionStart hook: deliver the session protocol's rules — the Knowledge Base's
`claude-project-template/global/PROTOCOL.md` — to this project, in parts.

Why this exists (2026-11-18): `~/.claude/CLAUDE.md` loads into every session on
the machine, in every repo, and into most subagents, so whatever it imports is
paid everywhere. It imported PROTOCOL.md, which only matters in a project on
the protocol: 14 of the 55 project folders on the machine where this was
measured. (There the import had in fact loaded nothing since 2026-09: the
Knowledge Base path has spaces, and Claude Code ends an import path at an
unescaped space and skips a path it cannot open, without a word. The install
now escapes them; see install-global.py.) Claude Code has no import that
depends on the repo: a project file importing from outside the repo needs a
once-per-project approval, and a "no" disables it for good without a word. So
the rules now travel the way the state docs already do, through this project's
own start hook, and the global install imports only `PROTOCOL_ENTRY.md`: when
the protocol applies, how to integrate it, and "if the rules are not in your
context, read them". That last line covers a project whose scripts predate
this one, a hook that did not fire, and a resumed session.

Delivery: Claude Code caps one hook string at 10,000 characters (more arrives
as a 2,000-character preview the model is not asked to read), so settings.json
wires this script N times, `--slice 1..N`, and each invocation emits slice N,
cut at section boundaries. Every invocation slices the same file the same way,
so there is no cache and nothing to coordinate. Wired on the startup, clear
and compact sources: after a compaction the rules must come back, as they did
when CLAUDE.md carried them. Not on resume: the resumed conversation already
holds them. A slice the wiring has no entry for is announced, loudly, in the
last slice that is delivered.

Not counted in the start payload's budget (`payload.target_chars`): it is a
fixed cost no project can shrink, with its own ceiling (PROTOCOL.md → "Why
this file is short"), and it was not counted while CLAUDE.md carried it.
Part 1's header prints its size so it stays in view.

An install from before 2026-11-18 still imports PROTOCOL.md into every session
when its path has no space; then this hook sends one line saying so instead of
a second copy. With a space in the path that import never loaded, and the
hook delivers the rules as usual.

Usage:
    python .claude/scripts/protocol-rules.py --slice N   # the hook (reads the hook JSON on stdin)
    python .claude/scripts/protocol-rules.py --check     # sizes against the wiring; exit 1 if it does not fit
    python .claude/scripts/protocol-rules.py --dump      # every slice as delivered, for a test

Silent on every failure path (exit 0, no output), like the other hooks; a
missing global install is reported by session-start-context.py.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from protocol_config import global_protocol_path, global_rules_imported, project_dir  # noqa: E402

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

HARNESS_STRING_CAP = 10000
# A slice's body; the header (≤ 450) and an overflow notice (≤ 700) fit under the cap.
SLICE_BODY = 8800
TITLE = "Session protocol rules"


def units(s: str) -> int:
    """Length as the harness counts it (JavaScript string length, UTF-16)."""
    return len(s.encode("utf-16-le")) // 2


def _arg(flag: str) -> str | None:
    if flag in sys.argv:
        i = sys.argv.index(flag)
        if i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return None


def wired(proj: pathlib.Path) -> dict[str, int]:
    """Matcher → how many `protocol-rules.py --slice N` entries it wires."""
    out: dict[str, int] = {}
    try:
        data = json.loads((proj / ".claude" / "settings.json").read_text(encoding="utf-8"))
        for entry in (data.get("hooks") or {}).get("SessionStart") or []:
            n = sum(1 for h in entry.get("hooks") or []
                    if "protocol-rules" in str(h.get("command", "")) and "--slice" in str(h.get("command", "")))
            if n:
                out[str(entry.get("matcher", ""))] = out.get(str(entry.get("matcher", "")), 0) + n
    except (OSError, ValueError, AttributeError, TypeError):
        pass
    return out


def chunks(text: str) -> list[str]:
    """The file cut into paragraphs, a heading or a `---` rule glued to the
    paragraph after it so no slice ends on a bare heading. Joined back, they
    are the file. (Whole sections packed worse: one long section left a slice
    half empty, and 27,339 characters needed five slices instead of four.)"""
    out: list[str] = []
    glue = ""
    for para in re.split(r"(?<=\n\n)", text):
        if not para:
            continue
        s = para.strip()
        if s == "---" or (s.startswith("#") and "\n" not in s):
            glue += para
            continue
        out.append(glue + para)
        glue = ""
    if glue:
        out.append(glue)
    return out


def _split(sec: str, cap: int) -> list[str]:
    """A paragraph longer than a slice, cut at line breaks, else hard."""
    out, cur = [], ""
    for piece in sec.splitlines(keepends=True):
        while units(piece) > cap:  # one paragraph longer than a slice: cut it hard
            if cur:
                out.append(cur)
                cur = ""
            out.append(piece[:cap])
            piece = piece[cap:]
        if cur and units(cur) + units(piece) > cap:
            out.append(cur)
            cur = ""
        cur += piece
    if cur:
        out.append(cur)
    return out


def slices(text: str, cap: int = SLICE_BODY) -> list[str]:
    """Paragraphs packed greedily into slices of at most `cap`; "".join() is the file."""
    out, cur = [], ""
    for sec in chunks(text):
        if units(cur) + units(sec) <= cap:
            cur += sec
            continue
        if cur:
            out.append(cur)
            cur = ""
        if units(sec) <= cap:
            cur = sec
        else:
            *full, cur = _split(sec, cap)
            out.extend(full)
    if cur:
        out.append(cur)
    return out


def header(n: int, m: int, path: pathlib.Path, size: int) -> str:
    if n == 1:
        return (
            f"## {TITLE} — part 1 of {m} (start hook, `protocol-rules.py`)\n"
            f"_This project is on the session protocol. These are its rules: `{path.as_posix()}`, "
            f"{size:,} bytes, read live from the Knowledge Base on this machine. They carry the same weight as "
            "CLAUDE.md. Read every part; they arrive in any order. A fixed cost, not counted in the start "
            "payload's budget._\n\n"
        )
    return f"## {TITLE} — part {n} of {m} (continued)\n\n"


def overflow_note(missing: list[str], avail: int, path: pathlib.Path) -> str:
    first = next((ln for ln in missing[0].splitlines() if ln.startswith("## ")), missing[0][:60])
    return (
        f"\n\n🚨 **{len(missing)} more part(s) of the rules, {sum(units(s) for s in missing):,} chars, did not fit the "
        f"{avail} `--slice` entries wired in `.claude/settings.json` and were NOT delivered.** Read `{path.as_posix()}` "
        f"from the heading \"{first.strip('# ').strip()}\" to the end before going on, and say so in the status "
        "report. PROTOCOL.md grew past its delivery: shrink it (\"Why this file is short\"), or wire another slice "
        "in the template.\n"
    )


def build(text: str, path: pathlib.Path, avail: int) -> list[str]:
    """What each wired entry delivers, in order. Fewer entries than slices: the
    last one that exists carries the overflow notice."""
    body = slices(text)
    m = len(body)
    size = len(text.encode("utf-8"))
    shown = body if avail >= m else body[:avail]
    out = [header(i, m, path, size) + s for i, s in enumerate(shown, 1)]
    if avail < m and out:
        note = overflow_note(body[avail:], avail, path)
        last = out[-1]
        if units(last) + units(note) > HARNESS_STRING_CAP - 100:
            last = last[: HARNESS_STRING_CAP - 100 - units(note) - 60] + "\n…[cut to make room for the notice]"
        out[-1] = last + note
    return out


def emit(text: str) -> None:
    sys.stdout.write(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}))


def check(proj: pathlib.Path, path: pathlib.Path | None) -> int:
    if not path or not path.exists():
        print("protocol-rules: no global install on this machine (~/.claude/CLAUDE.md names no PROTOCOL.md)")
        return 1
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    body = slices(text)
    w = wired(proj)
    print(f"{path.as_posix()}: {len(text.encode('utf-8')):,} bytes, {units(text):,} chars → "
          f"{len(body)} slice(s) of at most {SLICE_BODY:,} + header")
    worst = 0
    for i, part in enumerate(build(text, path, len(body)), 1):
        worst = max(worst, units(part))
        print(f"  slice {i}: {units(part):,} chars as delivered")
    fails = []
    if "".join(body) != text:
        fails.append("the slices do not join back into the file")
    if worst > HARNESS_STRING_CAP:
        fails.append(f"a slice is {worst:,} chars, over the harness's {HARNESS_STRING_CAP:,}-char string cap")
    if not w:
        fails.append("settings.json wires no `protocol-rules.py --slice N` entry")
    for matcher, n in w.items():
        state = "ok" if n >= len(body) else f"needs {len(body)}"
        print(f"  wired on `{matcher}`: {n} {state}")
        if n < len(body):
            fails.append(f"`{matcher}` wires {n} slice(s), {len(body)} needed")
    if global_rules_imported():
        print("  note: ~/.claude/CLAUDE.md still imports PROTOCOL.md (install from before 2026-11-18); "
              "the hook sends a one-line notice instead — rerun install-global.py")
    for f in fails:
        print(f"FAIL: {f}")
    print("OK" if not fails else "")
    return 1 if fails else 0


def main() -> None:
    # Like session-start-context.py: without CLAUDE_PROJECT_DIR (a tool shell), the
    # project is the one this script sits in, never the current directory.
    proj = pathlib.Path(project_dir() or pathlib.Path(__file__).resolve().parent.parent.parent)
    is_protocol = (proj / ".claude" / "protocol.json").exists() or (proj / "docs" / "CURRENT_STATE.md").exists()
    path = global_protocol_path()
    if "--check" in sys.argv:
        if not is_protocol:
            print(f"protocol-rules: {proj.as_posix()} is not a protocol project (no .claude/protocol.json)")
            sys.exit(1)
        sys.exit(check(proj, path))
    if not is_protocol:
        return  # not a protocol project: the entry file says the protocol is off
    if not path or not path.exists():
        return  # session-start-context.py reports the missing install
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if "--dump" in sys.argv:
        for part in build(text, path, len(slices(text))):
            sys.stdout.write(part + "\n\x00\n")
        return
    try:
        n = int(_arg("--slice") or 0)
    except ValueError:
        return
    if n < 1:
        return
    try:
        hook = json.loads(sys.stdin.read() or "{}") if sys.stdin and not sys.stdin.isatty() else {}
    except (OSError, ValueError):
        hook = {}
    if str(hook.get("source", "")) == "resume":
        return  # the resumed conversation already holds them
    if global_rules_imported():
        if n == 1:
            emit(
                f"## {TITLE} — already loaded\n`~/.claude/CLAUDE.md` on this machine still imports `PROTOCOL.md` "
                "itself (an install from before 2026-11-18), so the rules are in context and this hook does not "
                "send a second copy. Mention in the status report: rerun `install-global.py` on this machine "
                "(it imports `PROTOCOL_ENTRY.md` instead, so sessions outside a protocol project stop paying for "
                "the rules).\n"
            )
        return
    w = wired(proj)
    avail = min(w.values()) if w else len(slices(text))
    out = build(text, path, avail)
    if n <= len(out):
        emit(out[n - 1])


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:  # a hook never blocks a session
        sys.exit(0)
