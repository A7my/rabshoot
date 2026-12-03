# RabShoot - Customization (Re-branding) Guide

This guide shows a developer how to turn RabShoot into **your own product**: change the application
identifier, name, icons, colors, assets and interface strings. All paths are relative to the `source/`
folder of this package.

Example used below: you are renaming **RabShoot** to **AcmeReports**, identifier `com.acme.reports`.

- [0. Before you start](#0-before-you-start)
- [1. Product name and application identifier](#1-product-name-and-application-identifier)
- [2. Icons and images](#2-icons-and-images)
- [3. Colors and fonts](#3-colors-and-fonts)
- [4. Interface strings and languages](#4-interface-strings-and-languages)
- [5. The report email](#5-the-report-email)
- [6. Author credit and links](#6-author-credit-and-links)
- [7. Internal names (optional deep rename)](#7-internal-names-optional-deep-rename)
- [8. Version, build and release](#8-version-build-and-release)
- [9. Final checklist](#9-final-checklist)

---

## 0. Before you start

1. Follow **SETUP.md** section 2 and make sure the app runs unchanged (`npm run dev` plus the dev engine).
2. Use `git init && git add -A && git commit -m "baseline"` so you can review every change with `git diff`.
3. Find every place the old name is used at any time with:

   ```bash
   grep -rniE "rabshoot|rab-shoot|rab shoot" . \
     --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=target \
     --exclude=package-lock.json --exclude=Cargo.lock
   ```

Work in this order: visible brand (sections 1 to 6) first, internal names (section 7) last and only
if you want a complete rename.

---

## 1. Product name and application identifier

### 1.1 `app/src-tauri/tauri.conf.json` (the most important file)

| Key | Current value | What it controls | Change to (example) |
|---|---|---|---|
| `productName` | `RabShoot` | Installer name, Start menu entry, `.deb` package name (Linux package id is derived from it, e.g. `rab-shoot`), autostart entry | `AcmeReports` |
| `identifier` | `com.rabshoot.app` | Unique reverse-domain application id (used by the OS for app data, notifications, installers). **Must be unique to you.** Use letters, digits, `-` and `.` only | `com.acme.reports` |
| `app.windows[0].title` | `RabShoot` | Window title | `AcmeReports` |
| `app.windows[0].backgroundColor` | `#0A0B10` | Window color before the UI loads (match your dark background) | your dark bg |
| `version` | `0.1.6` | App version (see section 8) | `1.0.0` |
| `bundle.publisher`, `bundle.copyright` | `Mohamed Azmy` | Installer publisher / copyright | your company |
| `bundle.shortDescription`, `bundle.longDescription` | RabShoot text | Installer / package descriptions | your text |
| `bundle.homepage` | GitHub URL | Package homepage | your site |
| `bundle.category` | `Productivity` | Linux menu category | keep or change |
| `bundle.icon` | list under `icons/` | App icons (see section 2) | keep paths |
| `bundle.windows.nsis.headerImage`, `sidebarImage`, `installerIcon` | `icons/nsis-*.bmp`, `icons/icon.ico` | Windows installer artwork (see section 2) | keep paths |
| `bundle.windows.nsis.languages` | `English`, `Arabic` | Installer languages | adjust |
| `bundle.externalBin` | `binaries/rabshoot-engine` | Engine sidecar file name (internal, see section 7) | keep unless you do section 7 |

### 1.2 Other files that show the product name

| File | What to change |
|---|---|
| `app/index.html` | `<title>RabShoot</title>` (browser tab title in dev) |
| `app/package.json` | `"name": "rabshoot"` (npm package name; lowercase, no spaces) |
| `app/src-tauri/Cargo.toml` | `name`, `description`, `authors` (the Rust crate; if you change `name`, also change `rabshoot_lib` in `[lib]` and the call in `src/main.rs`) |
| `app/src-tauri/src/lib.rs` | Tray menu texts `Open RabShoot`, `Quit RabShoot`, tray tooltip `RabShoot`, the error text on startup and the build `expect(...)` message |
| `app/src-tauri/capabilities/default.json` | `description` text only (the window label `main` must stay) |
| `app/src/App.tsx` | The desktop notification title `RabShoot · <report name>` |
| `app/src/pages/Wizard.tsx` | `alt="RabShoot"` on the welcome logo |
| `app/src/components/connect.tsx` | Token name pre-filled on GitLab's token page: `?name=RabShoot` |
| `engine/rabshoot_engine/auth/github_device.py` | `description=RabShoot` in the GitHub token page link |
| `engine/rabshoot_engine/auth/gitlab_oauth.py` | `name=RabShoot` in the GitLab token page link |
| `engine/rabshoot_engine/auth/loopback.py` | Texts shown in the browser after sign-in ("RabShoot is connected to ...") |
| `engine/rabshoot_engine/__init__.py` | `APP_NAME = "RabShoot"` (used in emails and the Slack app) |
| `engine/rabshoot_engine/sources/slack.py` | The Slack app name / description / manifest (`manifest(app_name=...)`) and `PROJECT_URL` |
| `engine/rabshoot_engine/sources/github.py` | `User-Agent: RabShoot` sent to the GitHub API |
| `engine/pyproject.toml` | `description` |
| `.github/workflows/build.yml` | Release name `RabShoot {tag}` and the fixed installer file names `RabShoot-windows-x64-setup.exe`, `RabShoot-linux-amd64.deb`, `RabShoot-linux-x86_64.AppImage` |

> Tip: if you change the installer file names in `build.yml`, also update the download links in `README.md`.

### 1.3 OAuth applications (sign-in with GitHub / GitLab / Slack)

The app works without these (it falls back to personal access tokens). For one-click sign-in under your
own brand:

1. Create your own **GitHub App** (Device Flow enabled, read-only: Contents, Metadata, Pull requests,
   Issues). Set `RABSHOOT_GITHUB_CLIENT_ID` and `RABSHOOT_GITHUB_APP_SLUG`.
2. Create your own **GitLab.com application** (redirect `http://127.0.0.1:47113/callback`, scopes
   `read_api read_user`). Set `RABSHOOT_GITLAB_CLIENT_ID`.
3. Slack uses a per-workspace app created from the manifest in `engine/rabshoot_engine/sources/slack.py`
   (`manifest()`); change the app name there.

Set the ids as environment variables when running `scripts/build_engine.py`, or as repository variables
for the CI workflow.

---

## 2. Icons and images

### 2.1 Fastest way: regenerate everything from one logo

1. Replace `logo.png` (project root) with your logo. The script expects the **mark (symbol) in the upper
   ~57% of the image** and the wordmark/text below it. If your logo is different, edit `crop_mark()` in
   `scripts/make_icons.py` (the `0.57` factor) or replace the mark file by hand (see 2.2).
2. If your dark background is not `#0A0B10`, change `BG = (10, 11, 16, 255)` in `scripts/make_icons.py`.
3. Run (needs Pillow: `pip install pillow`):

   ```bash
   python scripts/make_icons.py
   ```

It writes all of these for you:

| Generated file | Used for |
|---|---|
| `app/src-tauri/icons/32x32.png`, `64x64.png`, `128x128.png`, `128x128@2x.png`, `icon.png` | App icons (Linux, window) |
| `app/src-tauri/icons/icon.ico` | Windows app and installer icon |
| `app/src-tauri/icons/Square*Logo.png`, `StoreLogo.png` | Windows store tiles |
| `app/src-tauri/icons/tray.png` | Tray icon |
| `app/src-tauri/icons/nsis-header.bmp`, `nsis-sidebar.bmp` | Windows installer header and sidebar |
| `app/public/mark.png` | Mark shown in the app sidebar and header |
| `app/public/logo.png` | Full logo on the welcome page (dark theme) |
| `app/public/favicon.png` | Browser tab icon (dev) |
| `engine/rabshoot_engine/assets/mark.png` | Logo inside the report email (96 px) |
| `assets/mark.png`, `assets/icon-1024.png` | Source marks for stores and docs |

### 2.2 Files you replace by hand

| File | Used for |
|---|---|
| `app/public/logo-light.png` | Full logo on the welcome page for the **light** theme (not generated; provide a version that is readable on white) |
| `docs/images/*.png` | Screenshots used by `README.md` and the user guides. Re-take them, or run `scripts/readme_shots.py` / `scripts/ui_screenshots.py` against a dev engine |

### 2.3 Check

After replacing icons, run `cd app && npx tauri icon ../assets/icon-1024.png` only if you prefer Tauri's own
generator instead of `make_icons.py` (it rewrites the whole `icons/` folder).

---

## 3. Colors and fonts

All UI colors come from CSS variables, so a re-color is a few lines.

### 3.1 UI colors: `app/src/styles.css`

Colors are **"R G B" channels** (so Tailwind opacity such as `bg-primary/15` keeps working). There are two
blocks: `:root` (light theme) and `:root.dark` (dark theme).

| Variable | Meaning |
|---|---|
| `--c-bg` | Page background |
| `--c-surface`, `--c-surface2` | Cards and panels |
| `--c-line` | Borders |
| `--c-ink` | Main text |
| `--c-muted` | Secondary text |
| `--c-primary`, `--c-primary-hover` | Brand color (buttons, links, focus) |
| `--c-violet`, `--c-violet-deep` | Secondary accent |
| `--c-ok`, `--c-warn`, `--c-danger` | Success, warning, error |

Example: brand green. In both blocks set `--c-primary: 16 185 129;` and `--c-primary-hover: 5 150 105;`.

### 3.2 Gradient and glow: `app/tailwind.config.js`

- `backgroundImage.brand` and `brand-soft`: the brand gradient `#2F7BFF` to `#8B5CF6` (used for logos and
  highlights). Replace both hex colors.
- `boxShadow.glow`: uses `rgba(47,123,255, ...)`; change to your primary color.
- `colors.*` map the CSS variables to Tailwind names; you normally do not edit them.

### 3.3 Other places with brand hex colors

| File | What |
|---|---|
| `app/src-tauri/tauri.conf.json` | `backgroundColor` `#0A0B10` |
| `app/src/styles.css` | `::selection` color `rgba(47, 123, 255, 0.35)` |
| `engine/rabshoot_engine/templates/report.html.j2` | The email's inline colors, e.g. `#2F7BFF` (see section 5) |
| `engine/rabshoot_engine/auth/loopback.py` | The "you can close this tab" page colors |
| `scripts/make_icons.py` | `BG` for the generated icon background |

Find all remaining brand hex colors with: `grep -rniE "2F7BFF|8B5CF6|0A0B10" . --exclude-dir=node_modules --exclude-dir=.git`.

### 3.4 Fonts

- UI fonts are Inter (English) and IBM Plex Sans Arabic, loaded in `app/src/main.tsx` through `@fontsource/*`.
- To change: install another `@fontsource/<font>` package, import its CSS in `main.tsx`, and edit
  `fontFamily.sans` / `fontFamily.arabic` in `app/tailwind.config.js`.

### 3.5 Theme, zoom and text size

Users can choose theme (system / light / dark), zoom and text size in Settings. The logic is in
`app/src/lib/appearance.ts`. The storage key `rabshoot.appearance` is internal (see section 7).

---

## 4. Interface strings and languages

### 4.1 Where the texts are

| File | Content |
|---|---|
| `app/src/i18n/en.ts` | **All English interface strings** (about 280 lines, grouped by page: welcome, email step, code step, Slack, AI, schedule, preview, history, settings) |
| `app/src/i18n/ar.ts` | **All Arabic strings**, same structure and keys |

The name "RabShoot" appears in about 18 places in each file. Change them with a careful find-and-replace
inside these two files only (Arabic text is right-to-left; keep the English product name inside Arabic
sentences as it is, or write your Arabic brand name).

The tagline "Collect • Combine • Send" is `app.tagline` in the same files (also in the email footer, section 5).

Keep the **keys** (the names on the left of `:`) unchanged; only edit the text values.

A few strings are written directly in code instead of the i18n files:

- `app/src-tauri/src/lib.rs`: tray menu and tooltip
- `app/src/App.tsx`: notification title
- `app/index.html`: page title

### 4.2 Add or remove a language

1. Copy `app/src/i18n/en.ts` to `app/src/i18n/<code>.ts` (for example `fr.ts`) and translate the values.
2. In `app/src/i18n/index.ts` import it and add it to `resources`:
   `resources: { en: {...}, ar: {...}, fr: { translation: fr } }`.
3. Extend the type `"en" | "ar"` in `applyLanguage()` and wherever the language is chosen
   (the language selector in `app/src/pages/Settings.tsx`).
4. For right-to-left languages set `dir` to `rtl` in `applyLanguage()` (already done for `ar`).
5. To make a language the default, change the fallback `"en"` in `app/src/i18n/index.ts`.

The language of the **report email itself** (not the interface) is set per report in the app and defaults
to English; the AI prompt lives in `engine/rabshoot_engine/ai.py`.

---

## 5. The report email

| File | What |
|---|---|
| `engine/rabshoot_engine/templates/report.html.j2` | HTML email: header logo (`alt="RabShoot"`), colors (inline styles, required by email clients), footer line "Sent with RabShoot - Collect • Combine • Send" (shown when the **branding** option is on) |
| `engine/rabshoot_engine/templates/report.md.j2` | Plain-text version, footer "- Sent with RabShoot" |
| `engine/rabshoot_engine/templates/report.edit.j2` | The editable-text version |
| `engine/rabshoot_engine/render.py` | The text footer string (`Sent with RabShoot`) and the logo content-id `rabshoot-mark` |
| `engine/rabshoot_engine/assets/mark.png` | The logo embedded in the email (see section 2) |
| `engine/rabshoot_engine/pipeline.py` | The `X-Mailer: RabShoot` header and the logo attachment file name `rabshoot.png` |

The footer is controlled by the "Show branding in the email" switch in each report's *Look* tab; the
setting text is in `en.ts` / `ar.ts` (`branding`). To remove the footer permanently, delete the
`{% if branding %}` block in `report.html.j2` and the footer line in `report.md.j2` and `render.py`.

After any change, check the result without sending anything:

```bash
python -m rabshoot_engine run "<report>" --dry-run     # writes rabshoot-preview.html
```

---

## 6. Author credit and links

The app shows a credit and project link in the sidebar:

- `app/src/components/Layout.tsx`: `AUTHOR = "Mohamed Azmy"`, `AUTHOR_URL` (the link behind the name) and `PROJECT_URL = "https://github.com/A7my/rabshoot"`. The sentence around the name is the string `app.by` in `en.ts` / `ar.ts`.
- `engine/rabshoot_engine/sources/slack.py`: `PROJECT_URL` (used in the Slack app description).
- `README.md`, `docs/user-guide.md`, `docs/user-guide.ar.md`, `docs/privacy.md`: product name, author and links.

Replace them with your own name and website. The license (`LICENSE.md` in the package root) allows
distributing your re-branded compiled application, but not the source code.

---

## 7. Internal names (optional deep rename)

These names are **not visible to users**. You can leave them as they are; a re-branded app works fine.
Rename them only if you want zero mention of "rabshoot" anywhere. Rename consistently, then rebuild and
run the tests.

| Name | Where | Notes |
|---|---|---|
| Python package `rabshoot_engine` | folder `engine/rabshoot_engine/`, `engine/pyproject.toml` (`include`, `package-data`, script), every `import rabshoot_engine`, `packaging/rabshoot-engine.spec`, `scripts/*.py`, tests | Rename the folder and use find-and-replace for `rabshoot_engine` |
| Engine executable `rabshoot-engine` | `packaging/rabshoot-engine.spec` (`name=`), `scripts/build_engine.py`, `app/src-tauri/tauri.conf.json` (`externalBin`), `app/src-tauri/src/lib.rs` (`.sidecar("rabshoot-engine")`), `engine/pyproject.toml` script | All must match exactly |
| Rust crate `rabshoot` / lib `rabshoot_lib` | `app/src-tauri/Cargo.toml`, `src/main.rs`; `scripts/bump_version.py` also searches `Cargo.lock` for `name = "rabshoot"` | Run `cargo build` once to refresh `Cargo.lock` |
| Data folder names | `engine/rabshoot_engine/paths.py`: `RabShoot` (Windows/macOS) and `rabshoot` (Linux) | **Changing this means existing users' data is no longer found.** Fine for a new product |
| Keychain service name | `engine/rabshoot_engine/secrets_store.py`: `SERVICE = "RabShoot"` | Same warning: tokens saved under the old name are not found |
| Environment variable prefix `RABSHOOT_` | `auth/__init__.py`, `paths.py`, `secrets_store.py`, `__main__.py`, `.github/workflows/build.yml`, `scripts/build_linux_deb.sh`, `SETUP.md` | Rename in every file together |
| Browser storage keys `rabshoot.lang`, `rabshoot.appearance`, `rabshoot.wizard` | `app/src/i18n/index.ts`, `app/src/App.tsx`, `app/src/lib/appearance.ts`, `app/src/pages/Wizard.tsx` | UI preferences only |
| Docker volume names `rabshoot-*` | `scripts/build_linux_deb.sh`, `packaging/linux/` | Build cache only |
| Local ports `47113` (GitLab callback, `auth/__init__.py`), `47114` (Slack callback, `sources/slack.py`) | those two files | Change only if they clash; update the OAuth redirect URLs to match |

After renaming, confirm nothing is left and everything works:

```bash
grep -rniE "rabshoot" . --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=target \
  --exclude=package-lock.json --exclude=Cargo.lock
cd engine && ../.venv/bin/python -m pytest -q
cd ../app && npm run typecheck
```

---

## 8. Version, build and release

Set the version everywhere with one command:

```bash
python scripts/bump_version.py 1.0.0
```

It updates `app/package.json`, `app/package-lock.json`, `app/src-tauri/tauri.conf.json`,
`app/src-tauri/Cargo.toml`, `app/src-tauri/Cargo.lock`, `engine/pyproject.toml` and
`engine/rabshoot_engine/__init__.py`.

Then build the installers (see **SETUP.md** section 2.4) or push a tag (`git tag v1.0.0 && git push origin v1.0.0`)
to let `.github/workflows/build.yml` build and publish them on GitHub.

Windows code signing: the installers are unsigned by default. To sign your own build, add your certificate
to the Tauri bundle settings (see <https://tauri.app/distribute/sign/windows/>) or sign the generated
`.exe` with `signtool`.

---

## 9. Final checklist

- [ ] `productName`, `identifier`, window `title`, publisher and descriptions changed in `tauri.conf.json`
- [ ] `app/index.html`, `package.json`, `Cargo.toml` names updated
- [ ] Tray menu texts, notification title and token-page names updated
- [ ] New `logo.png` (and `logo-light.png`) in place, `python scripts/make_icons.py` run
- [ ] Colors changed in `styles.css` and `tailwind.config.js`; email colors in `report.html.j2`
- [ ] `en.ts` and `ar.ts` texts updated (keys untouched)
- [ ] Email templates, footer and Slack app name updated
- [ ] Author, links, README and docs updated
- [ ] OAuth ids set (optional) and `APP_NAME` changed
- [ ] `grep` for the old name shows only what you intended to keep
- [ ] Engine tests pass, `npm run typecheck` passes, a `--dry-run` report looks right
- [ ] Installers built and tested on a clean Windows and Linux machine
