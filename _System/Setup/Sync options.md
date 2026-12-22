# Syncing the vault (Apple and non-Apple)

Two things must be true:
1. **Phone:** the Obsidian app can open the vault (to read and to capture into `00 Inbox`).
2. **Computer:** the vault is a normal local folder, so AI agents and schedulers can read and write it.

Plugin details checked against the Remotely Save README (Dec 2026); plans change, so check before you pay.

| Option | Phones | Computer | Cost | Notes |
|---|---|---|---|---|
| **Obsidian Sync** | iOS + Android | Win/Mac/Linux | paid | Easiest everywhere, end-to-end encrypted. Desktop vault is a local folder → agents work as-is. |
| **iCloud Drive** | iOS | Mac (Windows via iCloud app, flaky) | free tier | Put the vault in `iCloud Drive/Obsidian/`. Mac: `~/Library/Mobile Documents/iCloud~md~obsidian/Documents/`. |
| **Google Drive** | Android via FolderSync (two-way); iOS/Android via *Remotely Save* **PRO (paid)** | Drive for desktop | free tier | Obsidian can't open Drive folders directly. Desktop: choose "Mirror files" so the folder is real on disk. On iPhone, iCloud or Obsidian Sync is simpler. |
| **OneDrive (personal)** | iOS + Android via *Remotely Save* (free: App Folder only; full OneDrive is PRO) | OneDrive desktop | free tier | Desktop: mark the vault folder **Always keep on this device**. OneDrive for Business is not supported by Remotely Save. |
| **Dropbox** | iOS + Android via *Remotely Save* (free) | Dropbox desktop | free tier | Same: make the folder available offline. |
| **S3 / WebDAV / Nextcloud** | *Remotely Save* plugin (free) | Nextcloud client / rclone | varies | Self-hosted option. |
| **Syncthing** | Android (Syncthing-Fork), iOS (Möbius Sync) | Syncthing | free | Peer-to-peer, no cloud. |
| **Git** | Android/iOS via *Obsidian Git* plugin (slow on mobile) | git | free | Full history of every AI change; good for desktop-only setups. |

## Rules that prevent sync trouble
- Keep the vault **downloaded/offline** on the computer (no "online-only" placeholders); agents can't read placeholder files.
- Let agents run on **one computer only** (the one with the schedule) to avoid edit conflicts.
- Don't run an agent while you're editing the same note on your phone; Inbox-only capture on the phone avoids this.
- Exclude `.obsidian/workspace*.json` from sync/Git if conflicts appear.

## Capturing on Android
- **Quick note in Obsidian:** open Obsidian → new note; it lands in `00 Inbox` (preconfigured).
- **From other apps:** use an automation app (e.g. HTTP Shortcuts, Tasker) or a Markdown editor like Markor to save shared text as `00 Inbox/<date>.md` inside the synced folder.
- Chat-AI apps: use the "save" custom instruction from `_System/Setup/Phone capture.md`, then copy the result → Obsidian → new note → paste.
