# Agent instructions

Instructions for any AI coding agent (Claude, Cursor, etc.) working in this repository.

## Scope
- Personal portfolio website of Bissengali Yerassyl (KBTU) for TSIS #01, in Kazakh, Russian and English.
- Only static files in `src/` are deployed (InfinityFree `htdocs`). Documentation lives in `docs/`, AI evidence in `ai/`.
- Out of scope: login/authentication, databases, contact forms, tracking/analytics, third-party CDNs.

## Commands
```bash
# run locally
python3 -m http.server 8765 -d src        # open http://127.0.0.1:8765/
# automated checks (needs: pip install playwright; Chrome)
python3 tests/site_check.py               # local
python3 tests/site_check.py https://<site-url>/   # deployed site
# render diagrams
mmdc -i docs/diagrams/sitemap.mmd -o docs/diagrams/sitemap.svg
```

## Conventions
- Semantic HTML5; every content block is `<section data-section="...">` (intro, education, subjects, activities, projects, plans, contact, privacy).
- All visible text goes into `src/js/i18n.js` under the same key for `kk`, `ru`, `en`; HTML uses `data-i18n="key"` / `data-i18n-attr="attr:key"`.
- Language buttons keep `data-testid="lang-kk|lang-ru|lang-en"`; mobile menu button keeps `data-testid="menu"`.
- No inline `<script>`, `style=` or `on*=` handlers (CSP `script-src 'self'`). Only `https://` URLs. External links: `target="_blank" rel="noopener noreferrer"`.
- UTF-8 everywhere. CSS custom properties for colours; mobile breakpoint 760 px; respect `prefers-reduced-motion`.
- Never invent achievements, grades, numbers or dates. Never add phone numbers, addresses, IDs or secrets.
- Commit messages: imperative, prefixed with the task (`T4: ...`, `fix: ...`).

## Acceptance criteria
Every change must keep AC-01 … AC-10 in `docs/requirements.csv` passing, i.e. `python3 tests/site_check.py` reports only PASS:
language switching changes texts, title and `<html lang>`; no horizontal scroll at 375 px; mobile menu works; contact has no
private data; keyboard access with visible focus; identical i18n keys in all languages; no `http://` assets.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
