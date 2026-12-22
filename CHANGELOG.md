# Changelog

## v0.1.1 — 2026-12-23
- `lint.py`: quoted values such as `status: "raw"` and `aliases: ["Other name"]` no longer cause false warnings.

## v0.1.0 — 2026-12-23
Initial release.
- AI-first Obsidian vault structure (Inbox, Sessions, Ideas, Projects, Topics, Recaps, Personal, Archive).
- `AGENTS.md` rules and workflows: onboarding, save session, process inbox, weekly and monthly recap.
- Onboarding: say "get to know me" / "kenalan dulu"; the AI asks a few questions and, after your OK, saves `_System/Profile.md`.
- Works with any AI: agents via `AGENTS.md` (`CLAUDE.md`/`GEMINI.md` point to it), chat AIs via copy-paste prompts.
- `_System/Index.md` catalogue and append-only `_System/AI Log.md`.
- Idea lifecycle: raw → simmering → validated → project / dropped, with sleeping after 90 days.
- Setup guides for phone capture, AI tools incl. local LLMs, and syncing beyond iCloud.
- `scripts/lint.py` health check and `scripts/default-layout.py` (graph view colored by folder and status).
- Beginner guides in English and Bahasa Indonesia.
