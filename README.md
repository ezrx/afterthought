<p align="center"><img src="docs/icon.png" width="96" alt="AfterThought icon"></p>

<h1 align="center">AfterThought</h1>
<p align="center"><em>An AI-first second brain for Obsidian.</em></p>

![Graph view of the example vault: sessions in blue, ideas in yellow, projects in green, topics in purple, recaps in orange](docs/graph.png)

A second brain for people who **think out loud with AI**. You brainstorm (with ChatGPT, Claude, Gemini, …) or jot quick notes on your phone; an AI files everything into sessions, ideas, projects, topics and weekly recaps. Your own writing stays in a protected folder the AI never edits.

**You need one AI that can open folders on a computer** (Claude desktop app, Claude Code, Codex, Cursor, Gemini CLI, a local LLM) to file the Inbox; phone and chat AIs only capture.

Works with any AI: rules live in [`AGENTS.md`](AGENTS.md), the cross-tool standard read by Codex, Cursor, Copilot, Aider and others. `CLAUDE.md` and `GEMINI.md` just point to it. Chat-only AIs use the copy-paste prompts in `_System/Prompts`; phone capture is set up with [`_System/Setup/Phone capture.md`](_System/Setup/Phone%20capture.md).

**New here? Start with [HOW-TO-USE.md](HOW-TO-USE.md) · Bahasa Indonesia: [CARA-PAKAI.md](CARA-PAKAI.md).**

## Structure
```
00 Inbox/        raw captures (phone notes, pasted AI chats)
10 Sessions/     AI: one clean note per brainstorming session
20 Ideas/        AI: one note per idea, updated when it comes back
30 Projects/     AI + you: hub, Decisions, Open Questions per project
40 Topics/       AI: Maps of Content that grow from your tags
50 Recaps/       AI: weekly / monthly recaps
60 Personal/     you only — AI reads, never edits
99 Archive/
_System/         Templates, Prompts, Setup, Index.md (catalogue), AI Log.md
```
Inspired by PARA-style shallow folders and Hannah Swain Lovik's link-first approach: folders mean *type*, status lives in frontmatter, topics live in tags and links.

## Setup
1. Clone or download into your vault location, e.g. iCloud: `~/Library/Mobile Documents/iCloud~md~obsidian/Documents/` (then it syncs to Obsidian on iPhone/iPad).
   ```bash
   git clone <this-repo-url> "SecondBrain"
   ```
2. Open the folder in Obsidian ("Open folder as vault"). It opens on the **graph view** (empty until you save your first session; the screenshot above is an example vault) with nodes colored by folder (Inbox gray, Sessions blue, Ideas yellow, Projects green (darker for Decisions/Open Questions, light green for candidate projects in `_Simmering`), ideas ready to build orange and sleeping/dropped ideas beige, Topics purple, Recaps orange, Personal pink). New-note, attachment and template locations are preconfigured. Layout got messed up? Quit Obsidian and run `python3 scripts/default-layout.py`.
3. Optional: delete the repo files you don't need in a vault — `.git`, `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE`, `docs/`, `.github/` (keep whichever of `HOW-TO-USE.md` / `CARA-PAKAI.md` you read). Keep `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `_System/` and `scripts/`.
4. Say **"get to know me"** ("kenalan dulu") to an AI with folder access: it asks a few questions and saves `_System/Profile.md`, so every note is filed your way. See *Introduce yourself* in [HOW-TO-USE.md](HOW-TO-USE.md).
5. Do the **First test** in [HOW-TO-USE.md](HOW-TO-USE.md): save one chat, process the Inbox, see it appear in the graph.

## Not on Apple?
Google Drive, OneDrive, Dropbox, Obsidian Sync, Syncthing or Git all work — see [`_System/Setup/Sync options.md`](_System/Setup/Sync%20options.md). Android capture is covered there too.

## Using it with your AI
| AI | How |
|---|---|
| **Claude Code** | Open in the vault, run `/brain` (save current chat), `/brain inbox`, `/brain recap`. |
| **Claude desktop app** | Connect the vault folder; say "save this session" or "process inbox". Works from your phone too, while the computer is on and the app open. |
| **Codex / Copilot / Gemini CLI / opencode / Cursor** | Open in the vault and say "save this session", "process inbox" or "weekly recap" — they read `AGENTS.md`. Aider: `aider --read AGENTS.md`. |
| **ChatGPT / Claude.ai / Gemini app (phone)** | Paste the prompt from `_System/Prompts/Save session.md`, put the output in `00 Inbox`. Process later with an agent. |

Full guide incl. local LLMs (Ollama, LM Studio) and scheduling with cron / Task Scheduler: [`_System/Setup/AI compatibility.md`](_System/Setup/AI%20compatibility.md).

Automate the recaps with whatever scheduler your tool offers (Claude Code scheduled tasks, cron + `codex exec "weekly recap"`, etc.).

## Health check
```bash
python3 scripts/lint.py        # broken links, missing frontmatter, duplicate ideas, Inbox backlog
```

## Privacy
Your vault holds unfiltered thoughts. Before you rely on it:
- **Don't push your real vault to a public repo.** This repo is a template; if you version your own vault, keep that repo private.
- Cloud AIs (ChatGPT, Claude, Gemini, …) receive whatever notes they read. Keep anything you wouldn't send them in `60 Personal`, or use a local model.
- Scheduled agents run without asking; check `_System/AI Log.md` now and then.
- Sync providers store your notes; Obsidian Sync and Syncthing are end-to-end / peer-to-peer if that matters to you.

## Ringkasan (Bahasa Indonesia)
AfterThought adalah template vault Obsidian untuk "second brain" yang dirapikan AI. Brainstorming dengan AI apa pun → AI menyimpannya jadi catatan sesi, ide, project, topik, dan recap mingguan. Tulisan pribadi di `60 Personal` tidak pernah diubah AI. Aturannya di `AGENTS.md`, jadi bisa dipakai Claude, ChatGPT/Codex, Gemini, Cursor, dll. — termasuk model lokal (Ollama/LM Studio). Sync bisa lewat iCloud, Obsidian Sync, Google Drive, OneDrive, Dropbox, Syncthing, atau Git.

## License
[MIT](LICENSE) — free to use, modify and share. Contributions welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
