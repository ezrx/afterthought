# Prompt: save session (for chat AIs without file access)

Paste this at the end of a brainstorming chat (ChatGPT, Claude.ai, Gemini, …). Then paste the output into a new note in `00 Inbox`; an agent will file it later, or file it yourself in `10 Sessions`.

```
Summarize our conversation as an Obsidian markdown note. Use this exact format, in the language we spoke:

---
source: ai
type: session
created: <today YYYY-MM-DD>
via: <your name/model>
tags: [<3-6 lowercase tags>]
projects: [<project names mentioned, as "[[Name]]">]
---
# <short title>

## Context
## Key Points
## Decisions
## Ideas Raised   (one bullet per idea as [[Idea title]] — one-line description)
## Open Questions
## Next Steps     (as - [ ] tasks)

Rules: concise bullets, no facts we didn't discuss, mark guesses with "(AI assumption)". Output only the markdown.
```
