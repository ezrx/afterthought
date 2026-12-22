# How to use AfterThought (for beginners)

No coding needed. You only need **Obsidian** (free note app) and **an AI you already use** (ChatGPT, Claude, Gemini, …).

## The idea in one sentence
You **talk or jot**, the AI **tidies up**, and you **read the summary** later.

```
You chat with AI / jot a note   →   00 Inbox   →   AI tidies up   →   Sessions · Ideas · Projects · Recaps
```

## What is it good for?
For anyone who talks things through with AI or has thoughts scattered everywhere, not just tech people.

| Everyday situation | What you do | What you get |
|---|---|---|
| Asking ChatGPT for a week of meals and a shopping list | Type `save` at the end, paste it into the Inbox | A **Session** note with the menu and list, easy to find again |
| Planning a family trip (destination, budget, itinerary) over several chats | Brainstorm as usual whenever something comes up | A "Trip" **Project** page with every decision and what's still open |
| A sudden thought on the bus: "sell homemade cookies for the holidays" | Jot one line on your phone | An **Idea** note, linked when the idea comes back weeks later |
| Running a small business (stall, online shop, catering): prices, promos, suppliers | Discuss with AI, `save` each time | Business decisions and open questions in one **Project** |
| Kids, school, family health: asking AI about vaccine schedules or study tips | `save` the conversation | Tidy notes per theme you can look up later |
| Learning something new: a language, cooking, gardening, budgeting | Ask the AI questions | A **Topic** that grows by itself and links every related note |
| "What was I thinking about last month?" | Nothing — it runs on its own | A **weekly / monthly recap**: themes, recurring ideas, forgotten ideas |
| Private journal you don't want an AI to rewrite | Write it yourself in `60 Personal` | The AI reads it for context but never changes it |

## Set up once (15 minutes)
**A. The vault**
1. **Install Obsidian** on your computer and phone (obsidian.md).
2. On the AfterThought GitHub page → green **"Code"** button → **Download ZIP** → unzip. You get `afterthought-main`; rename it, e.g. `SecondBrain`.
3. **Move that folder somewhere that syncs** to your phone:
   - iPhone + Mac → Finder › iCloud Drive › **Obsidian** (this folder appears after opening Obsidian once on the iPhone).
   - Android / Windows → Obsidian Sync, Google Drive, OneDrive, … (see `_System/Setup/Sync options.md`).
4. In Obsidian on the computer: **Open folder as vault** → choose it. It opens on the graph (each dot = a note). **A new vault is empty, so the graph is empty too**; colored dots appear once you save your first session.
5. In Obsidian on the phone: open the same vault (iPhone: it shows up in the iCloud vault list).
6. (Optional) Tidy up the GitHub files. Safe to delete: `README.md`, `CARA-PAKAI.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE`, the `docs` and `.github` folders. Keep this guide if you still need it. **Don't delete** `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `_System` or `scripts`: the AI needs them.

**B. Your chat AI (ChatGPT, Gemini, Claude.ai)**

Chat AIs **cannot write into your vault**. They can only turn the chat into Markdown text; you paste it into Obsidian. To make that one word, `save`:
1. Copy this text (you can edit it later; it's also in `_System/Setup/Phone capture.md`):

```
When I write only "save", summarize our conversation as an Obsidian markdown note in the language we used:
frontmatter (source: ai, type: session, created: today YYYY-MM-DD, via: <your model>, tags: 3-6 lowercase tags, projects: ["[[Name]]"]),
then "# <short title>" and sections: Context, Key Points, Decisions, Ideas Raised ([[Idea title]] — one line each), Open Questions, Next Steps (- [ ] tasks).
If no project fits, leave projects empty. Concise bullets, no invented facts, mark guesses "(AI assumption)". Output only the markdown in one code block.
```

2. Paste it into:
   - **ChatGPT:** Settings › Personalization › **Custom instructions**.
   - **Gemini:** Settings › **Saved info** (or make a dedicated **Gem** and paste it into its instructions).
   - **Claude.ai:** create a **Project**, paste into *Project instructions*, and brainstorm inside that project.
3. Test: type `save` in any chat. The reply should be a note starting with `---`.

## Introduce yourself (5 minutes, once)
So the AI isn't generic, let it get to know you first. Open an AI that can open the vault folder (Claude Code, Claude desktop app, Codex, Cursor, Gemini CLI, …) and say **"get to know me"** (or "onboarding"; in Claude Code: `/brain onboarding`).
- The AI asks one at a time: **what to call you & which language, your job, the projects you're working on, which areas of life to capture, and what the vault is for**. Then a few optional ones together: AIs you use, how often you tidy up, people who come up often (name & role only), topics the AI must not touch, summary style. Skip anything.
- It does **not** ask for your address, phone, email, birth date, financial data or ID numbers.
- You see the result first; it's saved to `_System/Profile.md` only after you agree. The projects you name get their own page right away, so the graph isn't empty.
- From then on every note uses your language and style and links to the right project.
- **Stays current:** when a session brings up a new project or person, the AI adds one line at the end, e.g. *"Profile update: add project X. Save?"* The profile only changes if you say yes. You can also edit `Profile.md` yourself any time.

## First test (5 minutes)
After setup, run through it once end to end:
1. Chat briefly with your chat AI about anything, e.g. weekend plans.
2. Type **`save`**, copy the reply and paste it into a new note in Obsidian (it lands in `00 Inbox`).
3. On your computer, ask an AI that can open the vault folder: **"process inbox"** (see *Tidying up* below).
4. Open the graph again: there's now a blue dot (session) and maybe yellow ones (ideas). Done, your vault works.

## Daily use
**With ChatGPT / Gemini / Claude.ai (manual, ~30 seconds):**
1. Brainstorm with your AI like you normally do.
2. At the end, type **`save`**. The AI replies with one Markdown note.
3. Tap **Copy** under the AI's reply.
4. Open Obsidian → **new note** (goes to `00 Inbox` automatically) → **paste**. Any title is fine; the AI tidies it later.
5. (Optional, iPhone) The "Send to Inbox" Shortcut (see `_System/Setup/Phone capture.md`) turns steps 3–4 into one Share tap.

**With the Claude desktop app (automatic):** connect the vault folder to the chat and say **"save this session"**. Claude writes the note straight into the vault, no copy-paste. You can continue from your phone while the computer is on and the app is open.

Quick thought without AI? Just open Obsidian, new note, type, done.

## Tidying up (once a day or week)
> **Important:** a phone alone is not enough. Notes you paste land in `00 Inbox` and stay there until an AI **with access to the vault folder on a computer** files them (Claude desktop app, Claude Code, Codex, Cursor, Gemini CLI, a local LLM…). The phone is for capturing; the computer does the tidying. Without one, use the manual upload option below.

Something has to read the Inbox and file it. Pick one:
- **Easiest:** an AI that can open folders (Claude Code, Codex, Cursor, Gemini CLI). Open it in the vault folder and say **"process inbox"**. For a summary say **"weekly recap"**.
- **Claude desktop app:** connect the vault folder, then say **"save this session"** or **"process inbox"** in chat. You can continue the same chat from your phone, but only while your computer is on and the app is open.
- **Automatic:** schedule it (see `_System/Setup/AI compatibility.md`) and forget about it.
- **No such AI?** Upload the Inbox notes + `AGENTS.md` to ChatGPT/Claude and ask: *"Process these as AGENTS.md says and give me the files."* Paste the results into the right folders.

## Reading your AfterThought vault
- **Graph** (opens by default): colors show the type — blue sessions, yellow ideas (orange = validated, beige = sleeping/dropped), green projects (dark green = decisions/questions, light green = candidates), orange recaps, purple topics, gray inbox, pink personal. Bigger dots = more connected.
- **`_System/Index.md`**: one list of every idea and project with a one-line summary.
- **`50 Recaps`**: start here when you want the big picture.
- Click any `[[link]]` to jump between notes.

## Golden rules
- Don't organize — just capture. The AI files it.
- Your private writing goes in `60 Personal`.
- Wondering what the AI changed? Check `_System/AI Log.md`.
- Nothing is ever deleted; old stuff goes to `99 Archive`.

## FAQ
**Do I have to pay?** Obsidian is free. Your AI's free tier is enough to start; automatic scheduling needs a desktop AI tool.
**Is my data private?** Notes stay in your own folder. Any cloud AI you use sees what you give it; use a local model (Ollama/LM Studio) for sensitive stuff.
**I messed up the layout.** Quit Obsidian and run `python3 scripts/default-layout.py`, or just ignore it — your notes are fine.
