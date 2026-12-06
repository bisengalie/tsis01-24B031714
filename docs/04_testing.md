# Testing, security and quality (T6)

Traceability: every acceptance criterion AC-01 … AC-10 from [`requirements.csv`](requirements.csv) is mapped to at least one test in
[`tests.csv`](tests.csv) (column `ac_id`), together with the actual result, date, evidence and fix.

| AC | Tests |
| --- | --- |
| AC-01 texts and title change | T-01, T-02, T-13, M-02 |
| AC-02 html lang | T-03, T-10 |
| AC-03 education | T-04 |
| AC-04 subjects | T-05 |
| AC-05 HTTPS links in new tab | T-06, M-05 |
| AC-06 375 px, menu button | T-07, T-18, M-03 |
| AC-07 menu link closes menu | T-08, M-04 |
| AC-08 contact without private data | T-09, M-05 |
| AC-09 language remembered | T-10, M-02 |
| AC-10 keyboard, skip link, focus | T-11, T-12 |

## Automated checks
`tests/site_check.py` (Python + Playwright, Google Chrome headless) runs 21 checks: language switching, `html lang`,
content blocks, links, 375/320/768/1920 px layouts, mobile menu, keyboard focus, alt/labels, i18n dictionary consistency,
meta tags, CSP / inline handlers / `http://` references, page weight, 404 page and console errors.

- Run 1 (first AI version): [`evidence/test_run_1.txt`](evidence/test_run_1.txt) – 15 PASS, 5 FAIL.
- Final run: [`evidence/test_run_final.txt`](evidence/test_run_final.txt) – 21 PASS, 0 FAIL; results copied into `tests.csv`.
- Firefox/WebKit engines could not be installed in the test environment (network restriction), so cross-browser checks
  were done manually on the phone browser (see manual tests).

## Manual user testing
Manual tests M-01 … M-05 (proposed by the testing agent, `ai/exchange-03.md`) are executed on the **deployed HTTPS site** on a real
phone by the author and **at least one other person**.

**Status at tag v1.0:** the site was uploaded right before the deadline; the manual session had **not yet been carried out**
when v1.0 was tagged, so no manual results are claimed here. They will be recorded in `tests.csv` (rows M-xx) after the session.

| ID | Steps | Expected |
| --- | --- | --- |
| M-01 | Type `http://<site>` in the browser | Redirects to `https://`, padlock, no mixed-content warning |
| M-02 | Tap KK, RU, EN; choose RU, close browser, reopen | Every heading, menu item, button and tab title changes; Kazakh letters render; reopens in RU |
| M-03 | Portrait and landscape in each language | No sideways scrolling; menu and language buttons easy to tap |
| M-04 | Open menu, tap each section link | Page scrolls to section, heading not hidden, menu closes |
| M-05 | Read Contact; tap email and GitHub links | Contact link + privacy note, no phone/address; links open over HTTPS in new tab |

## Defects and corrections
| Defect | Found by | Correction | Evidence |
| --- | --- | --- | --- |
| T-05 always 0 cards (test looked for `article`) | run 1, exchange-04 | selector `.card` | commit 7518f39 |
| T-11 focus started after last clicked button | run 1, exchange-04 | reload before Tab | commit 7518f39 |
| Placeholders for major/school/email/GitHub (T-04, T-09, T-13 FAIL) | run 1, review R-02 | real data entered by author | final run |
| Language-button focus ring clipped | review R-01 | `outline-offset:-3px` | `evidence/focus_lang_button.png` |
| Accessible names did not contain visible label | review R-05 | "KK — Kazakh", "Menu: open navigation" | commit 89b4273 |
| Content hidden when printing | review R-07 | `@media print` rule | commit 89b4273 |
| Weak AC-01 test (one letter only) | testing agent, exchange-03 | T-01 compares every `data-i18n` text | final run |

## HTTPS, input validation, secrets, authentication, failure handling, backup
- **HTTPS:** InfinityFree free SSL certificate on the subdomain; `.htaccess` redirects HTTP → HTTPS; all links and assets are relative or `https://` (T-16).
- **Input validation:** the site has no forms and accepts no user input (contact is a `mailto:` link), so there is nothing to validate or inject. Translation attributes are limited to an allow-list (R-09).
- **Content Security Policy:** `default-src 'self'; script-src 'self'; style-src 'self'; object-src 'none'; form-action 'none'` (meta tag); no inline scripts or handlers.
- **Secrets:** no API keys, passwords or tokens exist in the project; the repository history was checked with `git log -p | grep -iE "password|token|secret|api[_-]?key"` (no matches except documentation text).
- **Authentication:** not used (`has_auth: false`), therefore no private area and no credentials.
- **Graceful failure:** custom `404.html` via `ErrorDocument`; `localStorage` access in `try/catch`; English fallback text when JavaScript is disabled; animations disabled with `prefers-reduced-motion`.
- **Backup:** full source in the public GitHub repository (tag `v1.0`); the deployed `htdocs` is a copy of `src/`.
