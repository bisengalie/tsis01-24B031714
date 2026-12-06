---
id: 2
date: 2026-12-06
tool: Claude (agent mode, coding sub-agent with file access)
model: Claude Opus 5.5
stage: implementation
---
## Prompt summary
Generate the first version of the website (index.html, CSS, i18n dictionary, JS, 404 page, favicon) from the requirements CSV and the design described in the prompt.

## Exact prompt
The exact prompt is saved unchanged in [`docs/evidence/initial_prompt.md`](../docs/evidence/initial_prompt.md) and reproduced in 03_AI_Evidence.pdf.

## Complete response
> I built the first version of the TSIS #01 site in /home/claude/tsis01-24B031714/src/, following docs/evidence/initial_prompt.md and after reading docs/requirements.csv. I checked it in headless Chrome (served locally over HTTP) at 375px and 1280px:
> - Nothing scrolls sideways at 375px.
> - At 375px the menu button appears and the KK/RU/EN buttons stay visible.
> - Tapping a link in the open menu closes the menu.
> - Pressing KK sets `lang="kk"` and the Kazakh page title.
> - After a reload the page is still in Kazakh and the KK button is pressed.
> - The console showed no errors.
> A script confirmed that kk, ru and en have the same 81 keys and that every `data-i18n` key used in the HTML exists. A text search of both HTML files found no inline scripts, `on*=` handlers or `style=` attributes. I did not test 404.html in the browser.
>
> **Files created (bytes):**
> - /home/claude/tsis01-24B031714/src/index.html: 9,884
> - /home/claude/tsis01-24B031714/src/css/style.css: 6,373
> - /home/claude/tsis01-24B031714/src/js/i18n.js: 17,977
> - /home/claude/tsis01-24B031714/src/js/main.js: 4,825
> - /home/claude/tsis01-24B031714/src/404.html: 3,044
> - /home/claude/tsis01-24B031714/src/favicon.svg: 347
> - Total: 42,450, well under the 200 KB limit in NFR-05. There are no other files except a `.gitkeep` that was already in src/.
>
> **Assumptions and choices to mention to the user:**
> 1. **No links for three projects.** Smart Campus, Fenix AI and NEURIX.kz have no links because the prompt gave no URLs. The only external links are `https://github.com/[[GITHUB]]/tsis01-24B031714` (in projects), the GitHub profile `https://github.com/[[GITHUB]]` (in contact), and `mailto:[[EMAIL]]`.
> 2. **Placeholder tokens.** [[MAJOR]], [[SCHOOL]], [[EMAIL]] and [[GITHUB]] are kept literally in the HTML and in all three languages in i18n.js. Replacing [[MAJOR]] and [[SCHOOL]] means editing both index.html and i18n.js.
> 3. **404 page paths.** 404.html loads its CSS, JS and favicon from root paths like `/css/style.css`, so it works at any URL depth. This assumes the site sits at the root of the InfinityFree subdomain. It also has `noindex` and uses the same language switcher with no nav.
> 4. **Width.** Content is 880px wide, but the header is 960px wide so the eight nav links fit on one line on desktop.
> 5. **Hiding content until scrolled into view only happens when JS runs.** main.js adds a `js` class to the page first. With reduced motion, or no IntersectionObserver, everything shows straight away.
> 6. **Menu button label.** Its aria-label switches between translated "open"/"close" text in JS rather than through `data-i18n-attr`. Escape closes the menu, and so does widening the window past 760px.
> 7. **Language rules.** The choice is saved in localStorage under the key `lang`, inside try/catch. `data-i18n-attr` accepts several `attr:key` pairs separated by `;`. The page title comes from the body's `data-title-key` (`meta_title`, or `nf_title` on the 404 page).
> 8. **Small screens.** Below 400px the name next to the logo and the word "Menu" are hidden visually, but the logo link and menu button still have translated aria-labels.
> 9. **Extra meta tags.** I added a `referrer` meta tag to index.html.
> 10. **Content.** Text stays within the facts in the prompt, with no invented awards, grades or numbers.
> 11. **Translations.** The Kazakh and Russian text is my own translation and should be proofread by the owner. Course names like "AI-driven" and terms like "vibe coding" stay in English.
>
> Nothing was written outside src/. Temporary check scripts and screenshots are in /tmp only.

The first usable output (all generated files) is saved unchanged in [`docs/evidence/first_output/`](../docs/evidence/first_output/) and committed as "T4: first AI-generated version of the website".

## Output used
All six generated files were used as the base of `src/`.

## Problems found
- Placeholders for personal facts still present (expected; filled later).
- Project cards for Smart Campus, Fenix AI and NEURIX.kz have no links (acceptable: links only when safe to publish).
- Kazakh/Russian texts need proofreading by the author.

## Changes made
See later commits: placeholders replaced with real data, fixes from the agentic review (`docs/05_ai_review.md`).

## Verification sources
- First automated run `docs/evidence/test_run_1.txt` (tests/site_check.py, Chrome): 15 PASS, 5 FAIL (3 due to placeholders, 2 due to test-script defects – see exchange-04).
