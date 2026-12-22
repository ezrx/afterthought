# Contributing to AfterThought

Thanks for helping! AfterThought is plain Markdown + one rules file, so most contributions are text.

## Good first contributions
- **Tested it with another AI?** Open an issue with the tool, model, what worked and what broke. This is the most useful feedback.
- **Sync / capture setups** for platforms we don't cover well (Android, Windows, Linux).
- **Template or prompt improvements** that make AI output more consistent.
- **Translations** of `HOW-TO-USE.md`.

## Ground rules
- Keep it **plugin-free**: everything must work with plain files and any AI.
- `AGENTS.md` is the single source of rules. `CLAUDE.md` / `GEMINI.md` only point to it.
- System text (folders, templates, rules) stays in English; note content follows the user's language.
- Don't add real personal notes to the repo — use fictional data in issues and PRs.
- Run `python3 scripts/lint.py` before opening a PR.

## How to send a change
1. Fork, create a branch, make the change.
2. Describe what you changed and which AI/tool you tested it with.
3. Open a pull request.

## Cloned before 23 December 2026?
The repo history was restarted at v0.1.0, so `git pull` and pull requests from an older clone won't work. Fork or clone the repo again and copy your change over. Notes in your own vault are not affected.
