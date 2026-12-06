# AI workflow and agentic review (T7)

## Tools and exchanges
All AI work was done with **Claude (Anthropic), model Claude Opus 5.5**, in the Claude app in agent mode: the main
conversation planned the work, and separate sub-agents with repository access did generation, testing review, debugging,
refactoring and code review. Exact prompts and complete responses are in [`../ai/`](../ai):

| # | Stage | File |
| --- | --- | --- |
| 1 | planning | `ai/exchange-01.md` |
| 2 | implementation (first version) | `ai/exchange-02.md` + `docs/evidence/initial_prompt.md`, `docs/evidence/first_output/` |
| 3 | testing | `ai/exchange-03.md` |
| 4 | debugging | `ai/exchange-04.md` |
| 5 | refactoring | `ai/exchange-05.md` |
| 6 | review | `ai/exchange-06.md` |

## Context given to the agent
Context engineering instead of vague prompts – every prompt named:
- the **requirements** file (`docs/requirements.csv`, FR/NFR/US/AC IDs) and the design (`docs/03_design.md`);
- the **repository map** (`src/` = deployed site, `docs/` = documentation, `tests/site_check.py` = automated checks) and `AGENTS.md` conventions;
- **constraints**: static InfinityFree hosting, HTTPS only, no CDN, CSP, no private data, kk/ru/en, no invented facts;
- the **relevant files** for the task (e.g. `docs/evidence/test_run_1.txt` for debugging) and a read-only rule so the agent could not change code unreviewed.

## Review findings
Review agent output: `ai/exchange-06.md`. Every important finding was checked by me before deciding.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Language-button focus ring is clipped by `overflow:hidden`; use inset outline | accepted | Confirmed in CSS (`overflow:hidden` + `outline-offset:3px`); after the fix a keyboard-focus screenshot shows the full ring (`docs/evidence/focus_lang_button.png`) | commit 89b4273, `src/css/style.css` `.lang-btn:focus-visible`; T-11 |
| R-02 | Placeholders `[[MAJOR]]`, `[[SCHOOL]]`, `[[EMAIL]]`, `[[GITHUB]]` must be filled; test should fail on `[[` | accepted | Real content was missing; T-13 already fails on `[[` | `src/js/i18n.js`, `src/index.html`; T-04, T-09, T-13 |
| R-03 | Add `.htaccess` with `ErrorDocument 404` and HTTP→HTTPS redirect | accepted | InfinityFree supports `.htaccess`; graceful failure and HTTPS are requirements (NFR-04) | commit 89b4273, `src/.htaccess`; deployed check D-02 |
| R-04 | Add `object-src 'none'`; send CSP `frame-ancestors`, HSTS and `nosniff` headers from `.htaccess` | corrected | Applied `object-src 'none'` in the meta CSP. Did **not** add HSTS: HTTPS on free subdomains depends on InfinityFree's shared certificate, which I do not control, and HSTS would lock visitors out if it ever fails; `mod_headers` on the free plan is not guaranteed | commit 89b4273, `src/index.html` line 6, `src/404.html` line 6; T-16 |
| R-05 | Accessible names must start with visible label (WCAG 2.5.3) | accepted | Voice-control users say "KK"/"Menu"; names now "KK — Kazakh", "Menu: open navigation" in all languages | commit 89b4273, `src/js/i18n.js`; T-12 |
| R-06 | Remove duplicated English text in HTML / avoid English flash | rejected | English text in HTML is a deliberate no-JS fallback (design decision DD-02); flash is < 100 ms on a 42 KB page; T-13 guards dictionary consistency | `docs/03_design.md` DD-02; T-13, T-20 |
| R-07 | Content hidden by reveal animation when printing | accepted | Confirmed in CSS: `.js .reveal{opacity:0}` also applies in print; added print rule | commit 89b4273, `src/css/style.css` `@media print` |
| R-08 | Sticky header can hide focused elements; add `scroll-padding-top`, close menu on focus leave | corrected | Added `scroll-padding-top: 5rem`; focus-leave closing not added (menu already closes on link choice and Escape) | commit 89b4273, `src/css/style.css`; T-08 |
| R-09 | Restrict `data-i18n-attr` to safe attributes | accepted | Cheap defence in depth against injecting `href`/`on*` from the dictionary | commit 89b4273, `src/js/main.js` `SAFE_ATTRS`; T-01 |
| R-10 | Remove `!important` on `.tag` | accepted | Same as refactoring proposal 4 (exchange-05) | commit 78f5524, `src/css/style.css` |

Summary: 7 accepted, 2 corrected, 1 rejected.
