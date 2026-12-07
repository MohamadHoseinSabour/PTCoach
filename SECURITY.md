# Security Policy

## Scope
This repository implements a local-first personal health intelligence system.

## Mandatory Controls
1. **No plaintext health data in Git**: All personal records live under `private/`, which is excluded by `.gitignore`.
2. **Private remote required**: Synchronization of encrypted backups is permitted only to an explicitly authorized **private** GitHub repository.
3. **Client-side encryption**: Private backups under `backups/encrypted/` are encrypted with AES-256-GCM (Scrypt key derivation or 256-bit local key) before staging. Keys are stored strictly outside this repository (e.g., `~/.ptcoach/backup.key`).
4. **No secrets or credentials**: Never store API keys, tokens, passwords, or private keys in repository files, commit messages, CI logs, or memory files.
5. **External API boundaries**: Never transmit personal health information (weights, diagnoses, logs, identifiers) to external nutrition or exercise APIs. Only generic food or exercise terms may be queried.
6. **Skill integrity**: Third-party skills are audited, pinned in `config/skills.lock.json`, and treated as advisory.

## Incident / Leak Response
Note that data committed to Git history can persist in prior commits, clones, and caches. If sensitive data is ever committed accidentally, stop synchronization immediately, rotate keys if applicable, and follow user-directed history scrubbing or repository recreation.
