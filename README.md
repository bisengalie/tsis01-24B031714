# TSIS #01 personal website

Vibe-coded, three-language (Kazakh / Russian / English) personal website with a documented engineering process.

## Student
- **Bissengali Yerassyl** · Student ID 24B031714 · KBTU
- Course: Software Engineering (CSCI2208) · Group: Tue, 16 - 19

## Links
- Website (HTTPS): https://yerassyl.free.nf
- Repository: https://github.com/bisengalie/tsis01-24B031714
- Release: tag `v1.0`
- Vibe-coding platform: Claude (Anthropic) – model Claude Opus 5.5 (no public share link)

## Scope
- One static, responsive page with eight blocks: intro, education, subjects, activities, projects, plans, contact, privacy (+ 404 page).
- Language switcher (KK / RU / EN) on every page, remembers the choice, updates `<html lang>` and the title.
- No login, no forms, no database, no tracking; nothing private is published.
- Out of scope: per-language URLs, CMS, authentication.

## How to run
```bash
python3 -m http.server 8765 -d src            # then open http://127.0.0.1:8765/
pip install playwright                         # once
python3 tests/site_check.py                    # automated checks on local copy
python3 tests/site_check.py https://yerassyl.free.nf/          # (optional) against deployed site
bash tools/build_pdfs.sh                       # rebuild submission PDFs from docs/
```
Deployment: upload the contents of `src/` (including `.htaccess`) into `htdocs/` of the InfinityFree account (File Manager or FTP).

## Repository map
```
README.md, AGENTS.md, LICENSES.md, submission.json
src/            website exactly as uploaded to htdocs (index.html, 404.html, css/, js/, favicon.svg, .htaccess)
docs/           01_requirements … 08_checkpoints, requirements.csv, tests.csv
docs/diagrams/  Mermaid sources (.mmd) + rendered SVG, wireframes
docs/evidence/  initial prompt, first AI output, test runs, screenshots
ai/             exchange-01 … exchange-06 (exact prompts and complete responses)
tests/          site_check.py – Playwright automated checks
tools/          scripts that build the submission PDFs and tests.csv
submission/     01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx
```

## Acceptance criteria
AC-01 … AC-10 in `docs/requirements.csv`; status per criterion in `docs/tests.csv`.

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
