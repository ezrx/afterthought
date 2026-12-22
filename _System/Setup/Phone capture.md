# Phone capture — getting thoughts into `00 Inbox` fast

The system only works if capturing takes seconds. Pick what fits your phone.

## A. iPhone: "Send to Inbox" share-sheet Shortcut
Lets you select text anywhere (a ChatGPT/Claude answer, Notes, Safari) → Share → **Send to Inbox**.

It saves two kinds of text correctly:
- a **"save" note from your AI** (already starts with `---`, often wrapped in ``` fences) → fences removed, saved as-is;
- a **quick thought** you typed → wrapped in a small `source: human` frontmatter.

In the **Shortcuts** app → **+** → name it `Send to Inbox`:
1. Tap **ⓘ** (details) → turn on **Show in Share Sheet**. Input types: **Text**. Under "If there's no input" choose **Ask For → Text** (so it also works as a quick note from the home screen or Action button).
2. Add **Replace Text**:
   - Find: `^\s*```[a-zA-Z]*\s*|\s*```\s*$`
   - Replace with: *(leave empty)*
   - In: **Shortcut Input**
   - Tap the arrow (›) and turn on **Regular Expression**.
3. Add **Format Date** → date: **Current Date**, format **Custom** `yyyy-MM-dd HHmm`.
4. Add **If** → input: **Updated Text** (from step 2), condition **begins with**, value `---`.
   - Inside **If**: add **Set Variable** → name `Note`, value **Updated Text**.
   - Inside **Otherwise**: add **Text**:
     ```
     ---
     source: human
     created: <Formatted Date>
     via: phone-shortcut
     ---
     <Updated Text>
     ```
     then **Set Variable** → name `Note`, value **Text**.
   - **End If**.
5. Add **Set Name** → input: variable **Note**, name `<Formatted Date>.md`.
6. Add **Save File** → input: **Renamed Item**; turn **Ask Where to Save** off; folder **iCloud Drive › Obsidian**, subpath `SecondBrain/00 Inbox/` (use your vault name). Overwrite: off.
7. Optional: **Show Notification** "Saved to Inbox".

**Test both cases** before relying on it: (1) in a chat type `save`, Copy the reply, then run the Shortcut from the Share sheet; the new file in `00 Inbox` must start with `---` and contain no ``` lines; (2) run it from the home screen, type one line; the file must have the `source: human` header.

Tip: assign it to the Action button or Back Tap (Settings › Accessibility › Touch › Back Tap) for one-tap capture.

## B. Custom instructions in your chat AI
Chat AIs can't write into the vault; this makes them produce a note you paste into `00 Inbox`. Add it to ChatGPT (Settings › Personalization › Custom instructions), Gemini (Settings › Saved info, or a Gem) or a Claude.ai Project's instructions, so typing **"save"** at the end of a chat produces a ready note:

```
When I write only "save", summarize our conversation as an Obsidian markdown note in the language we used:
frontmatter (source: ai, type: session, created: today YYYY-MM-DD, via: <your model>, tags: 3-6 lowercase tags, projects: ["[[Name]]"]),
then "# <short title>" and sections: Context, Key Points, Decisions, Ideas Raised ([[Idea title]] — one line each), Open Questions, Next Steps (- [ ] tasks).
If no project fits, leave projects empty. Concise bullets, no invented facts, mark guesses "(AI assumption)". Output only the markdown in one code block.
```
Then tap **Copy** → open Obsidian → new note → paste. On iPhone you can instead Share → **Send to Inbox** (part A).

## C. Android
No Shortcut needed: in the AI app tap **Copy** → open Obsidian → new note (it goes to `00 Inbox`) → paste. For sync and other capture options see `_System/Setup/Sync options.md`.

> A phone only captures. The Inbox is filed later by an AI with access to the vault folder on a computer.
