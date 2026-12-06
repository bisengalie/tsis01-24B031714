---
id: 6
date: 2026-12-06
tool: Claude (agent mode, read-only sub-agent with repository access)
model: Claude Opus 5.5
stage: review
---
## Prompt summary
Agentic code review of the whole repository against requirements, security, accessibility and maintainability.

## Exact prompt
> Context: repository /home/claude/tsis01-24B031714 for a TSIS #01 personal website. Read AGENTS.md, docs/requirements.csv (FR-01..FR-10, NFR-01..NFR-07, AC-01..AC-10), docs/03_design.md and all files in src/. Repository map: src/ = deployed static site (InfinityFree, HTTPS), docs/ = engineering docs, tests/site_check.py = Playwright checks. Constraints: static only, no CDN, CSP via meta tag, no private data, kk/ru/en. READ-ONLY task: do not modify any file.
> Task (agentic code review): Review the code against (a) the requirements, (b) security, (c) accessibility, (d) maintainability. List findings as a numbered table: ID (R-01...), severity (high/medium/low), file:line, finding, suggested fix. Give 6-10 findings, most important first. Note that [[MAJOR]], [[SCHOOL]], [[EMAIL]], [[GITHUB]] are known placeholders to be filled by the author — mention them at most once. Under 600 words.

## Complete response
> I reviewed AGENTS.md, docs/requirements.csv, docs/03_design.md, every file in src/ and tests/site_check.py. I did not change any file. The site is in good shape overall: no inline scripts, no http:// references, translated text is set with `textContent` (not innerHTML), the three languages have the same keys, and localStorage is wrapped in try/catch. The findings below are ordered by importance.
>
> | ID | Sev | File:line | Finding | Suggested fix |
> |---|---|---|---|---|
> | R-01 | high | src/css/style.css:100 + :34-36 | `.lang-switch { overflow:hidden }` clips the 3px focus outline that sits 3px outside each language button. The KK/RU/EN focus ring is therefore cut off or invisible, which breaks AC-10 and NFR-02. T-11 only checks that the computed outline is not `none`, so it misses this. | For `.lang-btn:focus-visible`, use `outline-offset:-3px` (or an inset box-shadow), or move the border-radius onto the buttons and remove `overflow:hidden`. |
> | R-02 | high | src/index.html:66-67, 113, 129-130; src/js/i18n.js:36-38, 119-121, 202-204 | The author still has to fill in the placeholders `[[MAJOR]]`, `[[SCHOOL]]`, `[[EMAIL]]` and `[[GITHUB]]`. Until then FR-03/AC-03 (major and school) and FR-08/AC-08 (working contact link) fail, and the GitHub links lead to 404s. | Fill them in, and make T-13 (or a new check) fail when it finds `[[` in src/. |
> | R-03 | medium | src/ (no .htaccess); tests/site_check.py:112-113 | 404.html is never set up as the error page, so InfinityFree will serve its own 404 page. T-17 only loads `/404.html` directly and expects status 200. There is also no HTTP→HTTPS redirect, although NFR-04 requires HTTPS for the site and all assets. | Add `src/.htaccess` with `ErrorDocument 404 /404.html` and an HTTPS redirect. Change T-17 to request a missing URL. |
> | R-04 | medium | src/index.html:6; src/404.html:6 | Some security controls cannot be set through a meta CSP: `frame-ancestors` (clickjacking), HSTS and `X-Content-Type-Options` are all missing. The policy also leaves out `object-src 'none'`. | Add `object-src 'none'` to the meta tag. Send `Content-Security-Policy` (including `frame-ancestors 'none'`), `Strict-Transport-Security` and `X-Content-Type-Options: nosniff` from .htaccess, if InfinityFree allows `mod_headers`. |
> | R-05 | medium | src/index.html:40-42, 44-46 | The accessible names do not contain the visible labels: "KK" is named "Switch to Kazakh", and "Мәзір" is named "Навигация мәзірін ашу". This fails WCAG 2.5.3 Label in Name, so voice-control users who say "click KK" get no match. | Start each name with the visible text, e.g. "KK – Қазақша". Or drop `aria-label` and rely on the visible text plus `lang` / `title`. |
> | R-06 | medium | src/index.html:56-58 and all sections; src/js/i18n.js | Every text exists twice: as the English fallback in HTML and in `I18N.en`. That goes against NFR-06 ("one translation file") and the two copies can drift apart. kk/ru visitors also see an English flash before JS swaps the text. | Add a test that the HTML fallback equals `I18N.en`. Optionally set the language early with a tiny external script in `<head>`. |
> | R-07 | medium | src/css/style.css:213; src/js/main.js:11, 133-147 | `.js .reveal` sets opacity to 0 until the section scrolls into view. When the page is printed, or jumped to with Ctrl+F or "find in page", sections can stay invisible. Visible content also blinks because the `js` class is only added when the deferred script runs. | Add `@media print { .reveal { opacity:1 !important; transform:none } }`. Reveal only below-the-fold sections, or skip the animation altogether. |
> | R-08 | low | src/css/style.css:54-57, 150 | The header is sticky, but `scroll-margin-top` only helps anchor jumps. Keyboard focus moving through cards or links can end up hidden under the header (WCAG 2.4.11). On mobile the open menu makes the header taller than 4.5rem. | Add `html { scroll-padding-top: 5rem }` and close the menu when focus leaves the nav. |
> | R-09 | low | src/js/main.js:58-71 | `data-i18n-attr` will write any attribute, including `href` or `on*`, from the dictionary. That is safe today because i18n.js is trusted, but it is an easy injection path if strings are ever edited carelessly. | Allow only `aria-label`, `content`, `title` and `alt`. |
> | R-10 | low | src/css/style.css:188-193 | `.tag` uses `!important` three times to override `.card p`. | Raise the selector's specificity instead (`.card .tag`) and remove the `!important`s. |
>
> **What's already fine:**
> - Colour contrast passes: muted text #4a4a4a is about 9:1 on white and the accent is about 7.6:1.
> - Total page weight is about 42 KB, well under the 200 KB limit in NFR-05.
> - The mobile menu has `aria-expanded`, closes with Escape and closes when you pick a link (AC-07).
> - Language detection works correctly for kk-KZ and ru-RU browser settings.
>
> **Worth fixing first:** R-01, R-03 and R-05. The current tests cannot catch any of them.

## Output used
Findings R-01..R-10, decisions recorded in docs/05_ai_review.md.

## Problems found
See decisions table in docs/05_ai_review.md (HSTS and duplicated fallback text were not applied as suggested).

## Changes made
See docs/05_ai_review.md; main commit 89b4273.

## Verification sources
Each accepted finding verified by re-running tests/site_check.py and by inspecting the changed lines; R-01 confirmed visually with keyboard focus screenshot.
