# RabShoot - Setup Guide

This guide covers **installation**, **configuration** and **basic usage**.

1. [Install the app](#1-install-the-app-option-1-installer)
2. [Run or build from source](#2-run-or-build-from-source-option-2)
3. [Configure it (first-run wizard)](#3-configure-it-first-run-wizard)
4. [Basic usage](#4-basic-usage)
5. [Settings, files and environment variables](#5-settings-files-and-environment-variables)
6. [Troubleshooting](#6-troubleshooting)

---

## 1. Install the app (Option 1: installer)

| System | File | How to install |
|---|---|---|
| Windows 10 / 11 (64-bit) | `RabShoot-windows-x64-setup.exe` | Double-click it. If Windows shows "Windows protected your PC", click **More info**, then **Run anyway** (the installer is not code-signed). |
| Ubuntu 22.04+, Debian 12+, Linux Mint 21+, Pop!_OS 22.04+ (64-bit) | `RabShoot-linux-amd64.deb` | In a terminal, in the folder with the file: `sudo apt install ./RabShoot-linux-amd64.deb` |

Then open **RabShoot** from the Start menu / apps menu.

- The app lives in the **system tray** and starts with your computer. Closing the window does **not**
  stop scheduled reports. Use **Quit** in the tray menu to stop it.
- On GNOME (default Ubuntu) the tray icon needs the "AppIndicator" extension.
- Uninstall: Linux `sudo apt remove rab-shoot`; Windows *Settings > Apps > RabShoot*.

---

## 2. Run or build from source (Option 2)

All commands below are run inside the `source/` folder of this package.

**Requirements**

| Tool | Version | Needed for |
|---|---|---|
| Python | 3.11 or newer | the engine |
| Node.js | 20 or newer (22 recommended) | the user interface |
| Rust (stable) + [Tauri system libraries](https://tauri.app/start/prerequisites/) | latest stable | the desktop shell and installers only |

### 2.1 Install the engine and run its tests

```bash
python -m venv .venv
.venv/bin/pip install -e "engine[dev]"        # Windows: .venv\Scripts\pip install -e "engine[dev]"
cd engine && ../.venv/bin/python -m pytest -q && cd ..
```

(Windows: use `..\.venv\Scripts\python` instead of `../.venv/bin/python`. If the tests need no keychain,
set `RABSHOOT_SECRETS=file`.)

### 2.2 Run the app in a browser (no Rust needed)

Terminal 1, the engine (stores everything in a local `.rabshoot-dev` folder and keeps secrets in a file):

```bash
RABSHOOT_HOME=$PWD/.rabshoot-dev RABSHOOT_SECRETS=file PYTHONPATH=engine \
  .venv/bin/python -m rabshoot_engine serve --port 8765 --token dev --no-catch-up
```

Terminal 2, the interface:

```bash
cd app
npm ci
npm run dev          # open http://localhost:1420  (add ?lang=ar for Arabic)
```

### 2.3 Run the full desktop app (needs Rust)

```bash
python scripts/build_engine.py     # builds the engine sidecar into app/src-tauri/binaries/
cd app
npm ci
npx tauri dev                      # desktop window with tray, autostart, notifications
```

### 2.4 Build the installers

```bash
python scripts/build_engine.py     # 1. engine sidecar
cd app && npx tauri build          # 2. Windows: NSIS .exe | Linux: .deb + .AppImage
```

The outputs are in `app/src-tauri/target/release/bundle/`. A Windows installer must be built on Windows.
For a Linux `.deb` that runs on Ubuntu 22.04+ / Debian 12+, run `scripts/build_linux_deb.sh` (it builds
inside Docker; the result goes to `release/`).

The CI workflow `.github/workflows/build.yml` does all of this automatically on GitHub when you push a
`v*` tag.

### 2.5 Command-line helpers

```bash
python -m rabshoot_engine list                       # accounts and reports
python -m rabshoot_engine run "<report>" --dry-run   # build a report, save rabshoot-preview.html, send nothing
```

---

## 3. Configure it (first-run wizard)

The first start opens a setup wizard (about 5 minutes). Every step explains where to click and has a
**Test** button. You can change everything later from the **Reports** and **Accounts** pages.

| Step | What to enter | Notes |
|---|---|---|
| 1. Sender email | Your mailbox (Gmail, Outlook/365, Yahoo, iCloud, Zoho, or any IMAP/SMTP) and an **app password** | Create the app password in your provider's security page; normal passwords usually do not work. Gmail needs 2-Step Verification turned on. |
| 2. Recipients | To / CC / BCC, **or** "reply in a thread": pick an existing email thread and reply-all | Thread mode finds the thread over IMAP. |
| 3. Code sources | GitLab (gitlab.com or self-hosted) and/or GitHub | Sign in with the one-click flow, or create a personal access token (read-only: `read_api` for GitLab, `repo` read for GitHub). Choose all projects with activity, or selected ones. Optionally filter by author. |
| 4. Slack (optional) | Workspace and the channels / chats to read | Skip it if you do not use Slack. Greetings and small talk are ignored. |
| 5. AI key | A Google Gemini API key | Free at <https://aistudio.google.com/apikey>. Paste it and press **Test**. |
| 6. Schedule | **Repeating** (time + days), **one time** (date + time), or **send now** | The time zone is detected automatically. |
| 7. Preview | See the exact email, or send a test to yourself | Nothing is sent to recipients until you finish. |

---

## 4. Basic usage

After setup, the **Reports** page lists each report with its next send time and last result.

| Action | What it does |
|---|---|
| **Send now** | Sends today's report immediately. Today's scheduled send is then skipped so nobody gets it twice. |
| **Send old report** | Opens a page where you pick a day that already passed, preview it, and send it. |
| **Preview** | Builds the report and shows the exact email without sending. |
| **Pause / Resume** | Stops or restarts a report's schedule. |
| **Edit** | Tabs for delivery, code, Slack, AI, schedule, look and preview. You can edit the report text by hand or polish it with AI before it is sent. |

More behavior:

- **Quiet days:** if there are no commits, merge requests, issues or Slack messages that day, the scheduled
  email is skipped (you can turn this off). A broken token is reported as a failure, not as a quiet day.
- **Computer was off at send time:** the missed report goes out when the computer starts (can be turned off).
- **Several reports:** for example one per team, each with its own sender, recipients, sources and time.
- **History:** keeps every run with the exact email that was sent. Failed runs can be re-sent.
- **Language:** English and Arabic, switchable in **Settings**.

The full end-user guide is in `source/docs/user-guide.md` (English) and `source/docs/user-guide.ar.md` (Arabic).

---

## 5. Settings, files and environment variables

**Where data is stored**

| What | Linux | Windows |
|---|---|---|
| Settings and accounts (JSON) | `~/.config/rabshoot` | `%APPDATA%\RabShoot` |
| History (SQLite) and saved emails | `~/.local/share/rabshoot` | `%APPDATA%\RabShoot` |
| Passwords and tokens | System keychain (GNOME Keyring / KWallet), or a private file if none exists | Windows Credential Manager |

**Environment variables**

| Variable | Meaning |
|---|---|
| `RABSHOOT_HOME` | Keep config and data in one folder (useful for development) |
| `RABSHOOT_SECRETS=file` | Store secrets in a private file instead of the system keychain |
| `RABSHOOT_GITHUB_CLIENT_ID`, `RABSHOOT_GITHUB_APP_SLUG` | Your own GitHub App for one-click GitHub sign-in (Device Flow) |
| `RABSHOOT_GITLAB_CLIENT_ID` | Your own GitLab.com OAuth app (redirect `http://127.0.0.1:47113/callback`, scopes `read_api read_user`) |

Without the OAuth ids the app still works: it guides the user to create a personal access token. To
bake the ids into your own installers, set them as repository variables for the CI workflow, or as
environment variables when you run `scripts/build_engine.py`.

---

## 6. Troubleshooting

| Problem | Fix |
|---|---|
| Windows says "Windows protected your PC" | Click **More info**, then **Run anyway**. The installer is not code-signed. To remove the warning for your own build, sign it with a code-signing certificate. |
| No tray icon on Ubuntu | Install and enable the "AppIndicator" GNOME extension. |
| "Login failed" for email | Use an **app password**, not your normal password. Check that IMAP/SMTP is enabled for the account. Some company Google Workspace admins disable app passwords; use another provider. |
| GitHub / GitLab sign-in does not appear | The OAuth client ids are not set, so the app asks for a personal access token instead. Create one with read-only scope and paste it. |
| Slack says the app limit is reached | A workspace needs only one RabShoot app. Ask a teammate for the existing app's Client ID ("My team already has the RabShoot app"), or have an admin free a slot. |
| "The RabShoot engine is not responding" | Quit RabShoot from the tray and start it again. If a copy is still running from before, close it first (the sign-in callback port may be busy). |
| Reports are skipped | A day with no activity is skipped on purpose. Turn off "skip empty days" in the report's schedule tab, or use **Send now**. |
| Missing keychain on Linux | Run with `RABSHOOT_SECRETS=file`, or install and unlock GNOME Keyring / KWallet. Settings shows which storage is used. |
| AI step fails or is slow | The Gemini model may be busy. The app tries fallback models automatically; press **Test** on the AI step to confirm your key works. |
| Tests fail on a clean machine | Run them with `RABSHOOT_SECRETS=file` and Python 3.11+. |

Want to rename the product, change colors, icons or texts? See **CUSTOMIZATION.md**.
