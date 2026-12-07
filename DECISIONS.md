# Technical Decisions

## 2026-12-07 — Build zero-PHI mobile-first static companion in site/ with browser localStorage
- **Decision**: Add a mobile-first RTL Persian static web app under `site/` with `.github/workflows/pages.yml`, storing all personal workout loads, checks, timers, and user-entered logs exclusively in browser `localStorage`, and bundling 12 verified Wikimedia Commons exercise images locally under `site/assets/exercises/`.
- **Reason**: User requested a mobile-first GitHub Pages companion with quick shortcuts, browser persistence, and exercise media references, while `AGENTS.md` and `SECURITY.md` prohibit publishing plaintext personal health records on GitHub or GitHub Pages.
- **Alternatives**: Including personal measurements in static HTML (violates privacy policy) or hotlinking Wikimedia URLs directly (caused HTTP 429 rate limits).
- **Consequences**: `site/` is fast, offline-friendly for images, strictly non-sensitive, and ready for Pages deployment if user's GitHub plan permits Pages on private repos.

## 2026-12-07 — Confirm project name PTCoach and enforce private-repo / encryption policy
- **Decision**: Standardize project name as `PTCoach` (Personal Training Coach) in the existing workspace. Store personal health records locally in `private/` (gitignored) and block remote push of health backups while `origin` remains public and plaintext sync is unapproved.
- **Reason**: User confirmed `PTCoach` naming and consented to persistence, while `origin` is currently public on GitHub. Pushing unencrypted health data to a public repository violates `SECURITY.md` and `AGENTS.md`.
- **Alternatives**: Pushing non-sensitive code only vs creating a new private repo.
- **Consequences**: Personal data is safely persisted locally in `private/`; remote health backup sync awaits user converting `PTCoach` to Private and confirming encrypted backup sync.

## 2026-12-07 — Use Python cryptography AES-256-GCM for client-side backups
- **Decision**: Implement client-side authenticated encryption (`src/synchronization/crypto.py`) using `cryptography` (AES-256-GCM + Scrypt KDF) with key storage outside the repository.
- **Reason**: `age` and `gpg` CLIs are not installed on the host, while `cryptography 47.0.0` is available in Python 3.12.10 and provides standard, auditable AEAD encryption without external binary dependencies.
- **Alternatives**: Installing `age` via package manager or deferring encrypted backups.
- **Consequences**: Portable across any environment with Python + `cryptography`. Backup format is versioned (`PTCOACH_ENC_V1`) for deterministic recovery.

## 2026-12-07 — Install audited workspace skills under .agents/skills/
- **Decision**: Clone all 8 required skill repositories to scratch, audit all scripts and markdown files, and install 9 verified skill folders under `.agents/skills/` pinned by commit hash in `config/skills.lock.json`.
- **Reason**: Antigravity discovers workspace skills from `.agents/skills/*/SKILL.md` with highest precedence, ensuring portable cross-session discovery without executing untrusted installers.
- **Alternatives**: Global `~/.gemini/config/skills/` installation.
- **Consequences**: Skills travel with the repository while remaining version-pinned and auditable.
