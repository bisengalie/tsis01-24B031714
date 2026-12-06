---
id: 5
date: 2026-12-06
tool: Claude (agent mode, read-only sub-agent with repository access)
model: Claude Opus 5.5
stage: refactoring
---
## Prompt summary
Ask for small behaviour-preserving refactorings of main.js and style.css.

## Exact prompt
> Context: repository /home/claude/tsis01-24B031714, static three-language website in src/ (index.html, 404.html, css/style.css, js/i18n.js, js/main.js). Conventions in AGENTS.md. READ-ONLY task: do not modify any file.
> Task (refactoring stage): Review src/js/main.js and src/css/style.css for maintainability. Propose at most 4 refactorings that reduce duplication or complexity WITHOUT changing behaviour or the data-testid / data-section markers, each with: what, why, and the exact code (before -> after). Prefer small, safe changes. Under 450 words.

## Complete response
> I read `src/js/main.js`, `src/css/style.css`, AGENTS.md and the tests. No file was changed. Here are four small refactorings. None of them change behaviour or touch the `data-testid` / `data-section` / `aria-*` markers the tests read. I have not run `python3 tests/site_check.py` against them.
>
> **1. JS: one `isMenuOpen()` helper**
> - **What:** The check `menuBtn.getAttribute("aria-expanded") === "true"` appears 3 times (lines 47, 107, 118). Replace it with one helper.
> - **Why:** The menu state is then read in one place, and the Escape handler is easier to read.
> ```js
> // add after menuBtn/header (line 43)
> function isMenuOpen() { return menuBtn.getAttribute("aria-expanded") === "true"; }
> // L47:  var open = menuBtn.getAttribute("aria-expanded") === "true";  ->  var open = isMenuOpen();
> // L107: setMenu(menuBtn.getAttribute("aria-expanded") !== "true");  ->  setMenu(!isMenuOpen());
> // L118: ... && menuBtn.getAttribute("aria-expanded") === "true")     ->  ... && isMenuOpen())
> ```
>
> **2. JS: an `each()` helper and one cached list of language buttons**
> - **What:** There are 6 hand-written index loops over NodeLists, and `[data-lang]` is queried twice (lines 78 and 88).
> - **Why:** This removes loop variables used only once (`i, j, b, n, m, r, s`) and one repeated DOM query.
> ```js
> // add near top
> function each(list, fn) { Array.prototype.forEach.call(list, fn); }
> var langButtons = document.querySelectorAll("[data-lang]");   // move above applyLanguage
> // L78-81 ->
> each(langButtons, function (btn) {
>   btn.setAttribute("aria-pressed", btn.getAttribute("data-lang") === lang ? "true" : "false");
> });
> // L88-93 ->
> each(langButtons, function (btn) {
>   btn.addEventListener("click", function () { applyLanguage(btn.getAttribute("data-lang"), true); });
> });
> // likewise: navLinks (L111), revealEls (L136, L146), data-i18n nodes (L58)
> ```
>
> **3. CSS: a colour token for the hard-coded `#ffffff`**
> - **What:** `#ffffff` is hard-coded 5 times (lines 47, 51, 108, 115, 125).
> - **Why:** AGENTS.md says colours should be CSS custom properties. Rendering stays identical.
> ```css
> :root { ... --on-accent: #ffffff; }
> /* L47, L51, L115: color: #ffffff;       -> color: var(--on-accent); */
> /* L108, L125:     background: #ffffff;  -> background: var(--bg); */
> ```
>
> **4. CSS: drop the three `!important` flags on `.tag`**
> - **What:** `.tag` uses `!important` only to beat `.card p`, which has higher specificity (0,1,1 against 0,1,0). Every `.tag` is a `<p>` inside a card (`index.html` lines 95–110).
> - **Why:** `!important` makes later overrides harder. The selector `.card .tag` (0,2,0) wins on its own. It also does not clash with `.card p:last-child`, because a tag is never the last child.
> ```css
> /* before */
> .tag { display:inline-block; font-size:.75rem !important; font-weight:600; letter-spacing:.03em;
>        text-transform:uppercase; color:var(--accent) !important; margin-bottom:.35rem !important; }
> /* after */
> .card .tag { display:inline-block; font-size:.75rem; font-weight:600; letter-spacing:.03em;
>              text-transform:uppercase; color:var(--accent); margin-bottom:.35rem; }
> ```
>
> **Also possible, but not in the four:**
> - `.lang-btn` and `.menu-btn` repeat the same button rules (`font: inherit; min-height: 2.25rem; cursor: pointer`). They could share one grouped rule.
> - `.js .reveal.is-visible` in the reduced-motion block (line 218) does nothing extra.
> - `min-width: 761px` in `main.js` duplicates the 760 px breakpoint. A short comment linking the two would help.
>
> To check after applying: run `python3 tests/site_check.py`. Tests T-03 (language buttons, `aria-pressed`) and T-08 (mobile menu, `aria-expanded`) cover the JS changes. For the CSS changes, look at the project cards and the active language button.

## Output used
Refactorings 1, 3 and 4 applied as proposed.

## Problems found
- Refactoring 2 (`each()` helper rewriting all loops) touches many lines shortly before the deadline with little benefit; not applied.
- In refactoring 1, the helper had to guard against a missing menu button on 404.html (`!!menuBtn &&`).

## Changes made
- `isMenuOpen()` helper (with null guard).
- `--on-accent` token; white backgrounds use `var(--bg)`.
- `.tag` → `.card .tag` without `!important`.

## Verification sources
Full test suite still PASS for T-03 and T-08 after the change; visual check of screenshots. Commit 78f5524.
