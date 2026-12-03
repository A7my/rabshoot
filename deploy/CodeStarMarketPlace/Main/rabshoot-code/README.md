# RabShoot - Source Package

**RabShoot** is a desktop app for Windows and Linux that writes your daily work report for you. It reads
the day's commits, merge/pull requests and issues from GitLab and GitHub, plus the Slack channels and
chats you pick, summarizes them with AI (Google Gemini), and emails the report from your own mailbox on
a schedule. Everything runs on your computer: there is no RabShoot server and no account to create.

Version: 0.1.6 · Interface languages: English and Arabic (right-to-left supported)

## What is in this package

| File / folder | What it is |
|---|---|
| `README.md` | This overview |
| `SETUP.md` | **Installation, configuration and basic usage** (installer and from source) |
| `CUSTOMIZATION.md` | **Developer guide to re-brand the product**: app identifier, name, icons, colors, assets and interface strings |
| `LICENSE.md` | License terms |
| `source/` | The complete source code |

Inside `source/`:

| Path | What |
|---|---|
| `app/` | React + TypeScript + Tailwind user interface (Vite) |
| `app/src-tauri/` | Tauri 2 desktop shell (Rust): window, tray, autostart, single instance, notifications |
| `engine/` | Python engine `rabshoot_engine`: sources (GitLab, GitHub, Slack), AI, email, scheduler, SQLite history, local API (FastAPI), and its tests |
| `packaging/` | PyInstaller spec for the engine and the Docker build for the Linux `.deb` |
| `scripts/` | Build, icon, version and screenshot helpers |
| `docs/` | End-user guide (English and Arabic), privacy document, screenshots |
| `.github/workflows/` | CI that tests the engine and builds the Windows and Linux installers |

## Where to start

1. **Just want to use the app?** Install the Windows `.exe` or Linux `.deb` that came with your purchase
   and follow **SETUP.md** ("Option 1").
2. **Want to run or build the code?** Follow **SETUP.md** ("Option 2").
3. **Want to sell or ship it under your own name?** Follow **CUSTOMIZATION.md**.

## How it works (short)

```
Desktop window (Tauri + React) <--HTTP + one-time token--> Engine (Python, 127.0.0.1 only)
Engine --> GitLab / GitHub / Slack (read only) --> Google Gemini (summaries) --> your mailbox (SMTP / IMAP)
```

The window starts the engine as a background process. The engine runs one scheduled job per report,
collects the day's activity, asks the AI to summarize it, renders a branded HTML + plain-text email and
sends it through your mailbox. Settings are JSON files, history is SQLite, and tokens and passwords are
kept in the system keychain.

## Privacy in one paragraph

RabShoot only reads from GitLab, GitHub and Slack. The data that leaves the computer goes to those
services, to the AI provider (code changes and selected Slack messages, with secret-looking values
masked and `.env`/key/lock files never sent), and to your own mailbox. Free AI tiers may use submitted
data to improve their models. Full details: `source/docs/privacy.md`.

## Support

Open **SETUP.md** first (the "Troubleshooting" section lists the common problems). The end-user guide is
in `source/docs/user-guide.md` (English) and `source/docs/user-guide.ar.md` (Arabic).
