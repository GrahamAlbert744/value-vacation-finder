# "Vacation value list" Artifact

- Slug: `c5513f70-973c-41d7-8326-567e710c0cc7`
- URL: https://claude.ai/artifact/RNCr7NgNPb9MvYvSo4BPBk
- Read mode: owner (private). If Graham shares it later, republishes must pass `shared_live`.
- Last published version: `1797212502-ff27` (2026-12-13, monthly scan vvf_20261213b re-scored after the 6 Atlantic Canada rows were re-priced with bag fees under Decision 002: 50 rows, 37 priced)
- Previous: `1797173631-08b4` (2026-12-13, weekly scan vvf_20261213: 20 rows, 12 priced)
- Earlier: `1796869492-3151` (2026-12-09, dry run: Lisbon, Bangkok, Quebec City)
- Note 2026-12-13: the scheduled task could not attach data/site/index.html with publish_files
  (folder not shared with the session), so it fell back to publish_version with the file's content.
- Note 2026-12-13 (run b): publish_files refused the repo path again. The page is now ~85 KB
  (one 60 KB data line), too big for publish_version or edit_version in one turn. What worked:
  copy data/site/index.html to the session scratchpad and publish_files from that copy.

Republish: `publish_files` with slug, base_version = the last version above,
files = [{as: index.html, path: <repo>/data/site/index.html}]. Then update this file.
If the publish reports a conflict, call `get_artifact` and use the live version.
