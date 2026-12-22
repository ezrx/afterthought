# Using this vault with any AI

The vault is just Markdown files + `AGENTS.md`. Anything that can read and write files can run the workflows; anything that can only chat can still feed it through the Inbox.

## Level 1 — Agents with file access (best)
Open a terminal / the tool **in the vault folder** and say *"save this session"*, *"process inbox"*, *"weekly recap"* or *"monthly recap"*.

| Tool | Reads rules from | Notes |
|---|---|---|
| Claude Code | `CLAUDE.md` → `AGENTS.md` | Also `/brain`, `/brain inbox`, `/brain recap`. |
| OpenAI Codex (CLI / IDE / app) | `AGENTS.md` | `codex exec` for scripting; it is read-only by default, so allow writes (see `codex exec --help`, e.g. `--sandbox workspace-write`). |
| Gemini CLI | `GEMINI.md` → `AGENTS.md` | `gemini -p "..."` for scripting. Free/individual Google accounts were moved to Antigravity CLI in June 2026; point it at `AGENTS.md` the same way. |
| GitHub Copilot (VS Code agent) | `AGENTS.md` | Open the vault as the workspace root. |
| Cursor, Windsurf, Zed | `AGENTS.md` (or point to it) | Open the vault as a folder. |
| Aider | not automatic | Run `aider --read AGENTS.md`. |
| opencode, Goose, Cline, Continue | `AGENTS.md` (or point to it) | Can run local models too. |

If a tool doesn't pick up `AGENTS.md` automatically, start with: *"Read AGENTS.md and follow it."*

## Level 2 — Chat AIs (ChatGPT, Claude.ai, Gemini, Copilot, Le Chat, …)
They can't touch your files, so they only produce notes:
1. Put the prompt from `_System/Prompts/Save session.md` in the app's custom instructions / project instructions, or paste it at the end of a chat.
2. Send the output to `00 Inbox` (see the capture guides in `_System/Setup/`).
3. An agent from Level 1, or a scheduled run, files it later.

ChatGPT / Claude.ai projects: you can upload `AGENTS.md` and `_System/Index.md` as project files so the chat knows your existing ideas and links to them correctly.

## Level 3 — Local LLMs (Ollama, LM Studio, llama.cpp, Jan)
- **As an agent:** use a tool from Level 1 that supports local models (opencode, Aider, Continue, Goose, Codex with an OpenAI-compatible endpoint) and point it at your Ollama / LM Studio server. Use a model that is good at tool use. Small models (under ~14B) often break frontmatter or miss duplicates — run `python3 scripts/lint.py` afterwards.
- **As a chat:** paste the Save-session prompt into Open WebUI / LM Studio chat and send the output to the Inbox, exactly like Level 2. Nothing leaves your machine.

## Scheduling without Claude
Any scheduler that can run a command works. Examples:

macOS / Linux (`crontab -e`):
```
10 22 * * *  cd "/path/to/vault" && codex exec --sandbox workspace-write "process inbox"
0 20 * * 0   cd "/path/to/vault" && codex exec --sandbox workspace-write "weekly recap"
0 9 1 * *    cd "/path/to/vault" && codex exec --sandbox workspace-write "monthly recap"
```
Windows: Task Scheduler → action `powershell -c "cd 'C:\path\to\vault'; codex exec --sandbox workspace-write 'process inbox'"`.
Swap in your tool's non-interactive mode: `claude -p "..."`, `gemini -p "..."`, `opencode run "..."`, `aider --read AGENTS.md --message "..."`. Give it permission to edit files in the vault (each tool has its own flag), otherwise it can only read.

## Checking the AI's work
- `_System/AI Log.md` lists every change.
- `python3 scripts/lint.py` finds broken links, missing frontmatter, likely duplicate ideas and unprocessed Inbox items.
- If you use Git, `git diff` shows exactly what the AI changed.
