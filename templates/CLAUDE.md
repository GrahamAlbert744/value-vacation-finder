# templates/: rules

Rules for files in this folder. The repo's root `CLAUDE.md` still applies; see `CONTEXT.md` here for what the folder holds.

- Templates hold layout only; data is injected by a script at a marked placeholder, never typed in.
- Escape every injected value; keep the page working when the data is empty.
- `vacation_list.html` is the Artifact page; the scoring script injects data at `/*__DATA__*/null`.
