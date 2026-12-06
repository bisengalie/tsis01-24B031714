---
id: 4
date: 2026-12-06
tool: Claude (agent mode, read-only sub-agent with repository access)
model: Claude Opus 5.5
stage: debugging
---
## Prompt summary
Diagnose two suspicious automated test failures (T-05, T-11) from the first run.

## Exact prompt
> Context: repository /home/claude/tsis01-24B031714. The first automated run is saved in docs/evidence/test_run_1.txt. READ-ONLY task: do not modify any file.
> Task (debugging stage): Two failures look suspicious: T-05 ("0 subject cards with name and description") and T-11 ("first focus: |https://github.com/[[GITHUB]]/tsis01-24B031714"). Inspect tests/site_check.py and src/index.html and determine for each failure whether the defect is in the website or in the test script. Give the root cause and the minimal code fix (exact replacement lines). Ignore T-04, T-09 and T-13 — they fail only because personal placeholders [[MAJOR]], [[SCHOOL]], [[EMAIL]], [[GITHUB]] are not filled yet. Under 300 words.

## Complete response
> Both failures come from the test script, not the website. src/index.html needs no changes. I didn't modify any repo file. I confirmed both causes with a separate Playwright script in /tmp/chk (Chromium, port 8799).
>
> **T-05: defect in the test (/home/claude/tsis01-24B031714/tests/site_check.py, line 60)**
> - Root cause: the query looks for `[data-section="subjects"] article`. The site's subject cards are `<li class="card">` elements, each with an `<h3>` and a `<p>` (src/index.html lines 75-78), and there are no `<article>` elements on the page. So the count is always 0.
> - Verified: running the same filter with `li.card` returns 4, and the test needs at least 4.
> - Fix: on line 60, replace `'[data-section="subjects"] article'` with `'[data-section="subjects"] .card'`.
>
> **T-11: defect in the test (line 84)**
> - Root cause: the test never resets focus. The click on `lang-en` (line 56) leaves focus on that button, so the Tab on line 84 moves to the next focusable element after it. On desktop the menu button is hidden, so focus skips to the first link in `<main>`, which is the GitHub link (line 113). That link has no class, which is why the output shows `|https://github.com/...`. The page is fine: the skip link `<a class="skip-link" href="#main">` is the first element in the tab order and shows a visible outline.
> - Verified: after a reload, the first Tab lands on `skip-link|#main` with outline `solid`, so the test passes.
> - Fix: insert this line just before line 84 (`page.keyboard.press("Tab")`):
>   ```python
>   page.reload(); page.wait_for_load_state("networkidle")
>   ```
>   The reload doesn't affect later tests, because T-13 and T-10 don't depend on focus or other page state.
>
> After these two edits, only the placeholder failures (T-04, T-09, T-13) should remain.

## Output used
Both root causes and both one-line fixes.

## Problems found
None – the agent verified both causes with its own Playwright script; I re-checked by re-running the suite.

## Changes made
- `tests/site_check.py`: selector `article` → `.card` (T-05).
- Reload before the keyboard check (T-11).

## Verification sources
Re-run: T-05 PASS (4 cards), T-11 PASS (first focus `skip-link|#main`, outline solid 3px). Commit 7518f39.
