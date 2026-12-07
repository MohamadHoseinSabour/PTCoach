# Privacy Policy & Data Governance

## Principles
1. **Explicit Consent**: Persistent storage of personal health records (`private/`) and remote synchronization of encrypted backups require explicit user authorization.
2. **Data Minimization**: Collect only information relevant to safe, evidence-based fitness, nutrition, and plateau evaluation. Sensitive medical fields are optional.
3. **Separation of Concerns**: Technical project memory (`PROJECT_MEMORY.md`, `DECISIONS.md`, `CHANGELOG.md`, `TODO.md`) must never contain personal health data, measurements, or diagnoses.
4. **User Control (Export, Correction, Deletion)**:
   - Historical records are append-only by default (corrections reference the superseded record ID).
   - The user retains the absolute right to redact or hard-delete any personal record at any time, overriding historical retention.
5. **Synthetic Testing Only**: All automated tests and CI checks must run exclusively on synthetic data.
