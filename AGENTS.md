# AGENTS.md — rules for any AI working in this vault

This folder is an **AfterThought** vault (an AI-first second brain in Obsidian): the human brainstorms (often with an AI), and the AI files, links and summarizes it. Any AI agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot, Aider, opencode, local models, …) working here must follow this file. Plain files only: no plugin or specific app is required.

## Folder map
| Folder | Written by | Contents |
|---|---|---|
| `00 Inbox` | anyone | Raw captures: quick phone notes, pasted AI chats. Emptied when processed. |
| `10 Sessions/YYYY/MM` | AI | One clean note per brainstorming session: `YYYY-MM-DD Title.md`. Not a transcript. |
| `20 Ideas` | AI | One idea = one note. Updated when the idea comes up again. |
| `30 Projects/<Name>` | AI + human | `<Name>.md` (hub), `Decisions.md`, `Open Questions.md`. Candidate projects are a single note in `_Simmering/<Name>.md` until the human makes them active; then they get their own folder. |
| `40 Topics` | AI | Maps of Content per theme, named in Title Case. Create one when a tag appears in ≥3 notes from ≥2 different sessions. |
| `50 Recaps` | AI | Weekly `YYYY-Www.md` / monthly `YYYY-MM.md` recaps. |
| `60 Personal` | human only | AI may read and link, **never edit**. |
| `99 Archive` | — | Done or no longer relevant. |
| `_System` | — | `Templates/`, `Attachments/`, `Prompts/` (copy-paste prompts for chat AIs), `Setup/` (guides). |
| `_System/Index.md` | AI | One-line catalogue of every idea, project and topic. Read this first. |
| `_System/AI Log.md` | AI | Append-only log of every change an AI makes. |
| `_System/Profile.md` | human | Who the human is: name, role, active projects, areas, preferences. Made by *Onboarding*. Read before every workflow. |

## Rules
1. Never edit `60 Personal` or any note with `source: human` in its frontmatter.
2. Never delete files. Processed Inbox items move to `99 Archive/Inbox processed/`. Other archiving only with the human's OK.
3. Every AI note has frontmatter: `source: ai`, `created`, `updated`, `sessions: ["[[...]]"]`, `tags`.
4. Before creating a note, search for an existing similar one (title, aliases, tags). If found, merge into it and add the session link; no duplicates.
5. Status lives in frontmatter `status:`; don't move folders to change status.
   - Ideas: `raw` (just captured) → `simmering` (came back or got detail) → `validated` (the human decided it's worth doing) → `project` (link the project) or `dropped`. Untouched 90+ days → `sleeping`.
   - Projects: `active` / `simmering` / `sleeping` / `done`.
   - Only the human moves something to `validated`, `project`, `dropped` or `done`; the AI may set `raw`, `simmering`, `sleeping`.
6. Write in the human's language, concise bullets. Add no facts that aren't in the source; mark guesses with "(AI assumption)".
7. Topics use lowercase tags (`#product`, `#health`) and `[[wikilinks]]`.
8. Use the templates in `_System/Templates`.
9. **Read `_System/Index.md` first** to find existing ideas/projects/topics (and their aliases) instead of scanning the whole vault. Open full notes only when needed.
10. **After any change**, append one line per run to `_System/AI Log.md` (newest at the bottom, never edit old lines):
    `- YYYY-MM-DD HH:MM · <agent/model> · <workflow> · created: [[A]], [[B]] · updated: [[C]] · moved: <file> → 99 Archive/...`
11. **After any change**, regenerate the affected rows of `_System/Index.md` (format below). Keep it sorted by title within each section.
12. Idea notes may have `aliases: [...]` for other names of the same idea; match on them when deduplicating.

## Index format (`_System/Index.md`)
```
## Projects
- [[Name]] · status · one-line summary · updated YYYY-MM-DD
## Ideas
- [[Title]] · status · one-line summary · aliases: a, b · updated YYYY-MM-DD
## Topics
- [[Topic]] · N notes
```

## Workflows
### Using the profile
If `_System/Profile.md` exists, every workflow follows it: write in its language and summary style, address the human as it says, link sessions to its active projects, prefer its starting tags, spell the people it lists exactly as written there, and schedule/frame recaps by its rhythm. Never copy profile content into other notes beyond these.
Keeping it current: at the end of *Save session* and *Process inbox*, if the source shows a new active project, a project that ended, or a new recurring person (name + role), add one line to your report: `Profile update: <changes>. Save?` Edit `Profile.md` (and its `updated`) only after the human's OK in chat; this is the only exception to rule 1, and it covers only those proposed lines. One-off mentions are not proposals. Log it as `profile update`.

### Onboarding
When the human says "onboarding", "get to know me" (or the same in their language, e.g. "kenalan dulu"), or `_System/Profile.md` doesn't exist when a workflow starts (then offer it once, don't force it):
1. Ask the core questions one at a time, in the human's language; every question may be skipped. Core: name to use & note language, role/job, active projects, life areas to capture, what they mainly use the vault for. For active projects, first read `_System/Index.md` and propose the existing active/simmering projects to confirm or correct, instead of asking from scratch (max 5, name + one-line goal). Then ask the optional ones together in one message: AI tools used, tidy-up rhythm & recap day, important people (name — role only), topics that stay in `60 Personal`, summary style.
2. Never ask for address, phone, email, full birth date, financial data or ID numbers.
3. Show the filled profile (template `Profile.md`) and write `_System/Profile.md` only after the human's OK. It is `source: human`: afterwards it changes only by the human, or by you after their OK (see *Using the profile*).
4. For each active project not in the Index: offer to create its hub from `Project.md` (`status: active`). Starting tags go into the profile, not into notes yet.
5. In monthly recaps, ask once whether the active projects are still the same.

### Save session
Summarize the current conversation:
1. Write `10 Sessions/YYYY/MM/YYYY-MM-DD Title.md` from `Session.md`.
2. For each idea: find it in `20 Ideas`. Exists → add a History line, update `updated` and `sessions`. New → create from `Idea.md`.
3. Project decisions / questions → append (dated, linked to the session) to `30 Projects/<Name>/Decisions.md` / `Open Questions.md`; create the project from `Project.md` if missing. Candidate projects → one note in `_Simmering/<Name>.md` with decisions and open questions inline.
4. If a tag now appears in ≥3 notes from ≥2 different sessions and has no MOC → create `40 Topics/<Topic>.md` (Title Case) with links. One session alone never creates a topic.

### Process inbox
Treat each file in `00 Inbox` as a session (a pasted chat = one session), run *Save session*, then move the original to `99 Archive/Inbox processed/`.

### Recap (weekly)
Read notes created/updated in the period (Sessions, Ideas, Projects) and write `50 Recaps/YYYY-Www.md` from `Weekly Recap.md`. Include: themes, recurring ideas, decisions, pending items (incl. number of unprocessed Inbox files), old simmering/sleeping ideas untouched >30 days worth reviving, and source links. Update the file if it already exists.

### Recap (monthly)
Same as weekly for the calendar month, written to `50 Recaps/YYYY-MM.md`, plus: how thinking shifted over the month, ideas that grew vs. faded, and a **housekeeping** pass — set ideas untouched 90+ days to `sleeping` (log it) and list them for the human to drop or revive.

Every workflow ends by updating `AI Log.md` and `Index.md`. Finish with a short list of files created/updated.
