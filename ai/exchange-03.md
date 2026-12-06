---
id: 3
date: 2026-12-06
tool: Claude (agent mode, read-only sub-agent with repository access)
model: Claude Opus 5.5
stage: testing
---
## Prompt summary
Coverage review of the automated Playwright checks against AC-01..AC-10 and the course website rules; request for manual test cases.

## Exact prompt
> Context: TSIS #01 personal website repository at /home/claude/tsis01-24B031714 (static site in src/, requirements in docs/requirements.csv with AC-01..AC-10, automated Playwright checks in tests/site_check.py). READ-ONLY task: do not modify any file.
> Task (testing stage): Compare tests/site_check.py with every acceptance criterion AC-01..AC-10 and with the course rules (language buttons data-testid lang-kk/ru/en, menu, html lang, data-section blocks, meta charset/viewport/title, alt text, no horizontal scroll at 375 px, HTTPS only). Produce: (1) a traceability table AC -> test IDs, (2) gaps — criteria or rules not covered or covered weakly, (3) up to 5 concrete manual test cases that a second person should execute on a real phone against the deployed site. Answer in under 450 words, Markdown.

## Complete response
> ## TSIS #01 test review: `tests/site_check.py` against AC-01..AC-10 (read-only, no files changed)
>
> ### 1. Traceability
>
> | AC | Tests | Strength |
> |---|---|---|
> | AC-01 language switch (texts + title) | T-01, T-02, T-03, T-13 | Weak |
> | AC-02 html lang | T-01, T-02, T-03, T-10 | Strong |
> | AC-03 education | T-04 | Weak |
> | AC-04 subjects | T-05 | Medium |
> | AC-05 HTTPS links in new tab | T-06, T-16 | Medium |
> | AC-06 375 px, no scroll, menu button | T-07, T-18, T-19 | Medium |
> | AC-07 menu link scrolls and closes | T-08 | Medium |
> | AC-08 contact + privacy, no phone/address | T-09, T-14 | Weak |
> | AC-09 RU remembered | T-10 | Medium |
> | AC-10 skip link, focus, reachability | T-11, T-12 | Weak |
>
> Rules: lang-kk/ru/en buttons are covered by T-01..03 and T-07. The menu is covered by T-07 and T-08. html lang is covered by T-01..03 and T-10. The data-section blocks are covered by T-14. Meta tags are covered by T-15. Alt text is covered by T-12. HTTPS is covered by T-06 and T-16.
>
> ### 2. Gaps
> - **`docs/tests.csv` is empty.** It has only the header row, so there is no written record linking ACs to tests.
> - **AC-01 is weak.** T-01 and T-02 only look for one Kazakh or Cyrillic letter. They never check that every `data-i18n` element changed, so leftover English text would still pass. T-03 checks `aria-pressed` only on the last button (RU).
> - **AC-03 is weak.** T-04 only checks for "KBTU". It does not check the major or the previous school.
> - **AC-04 is not checked for every card.** T-05 passes when at least 4 cards are complete, not all of them.
> - **AC-05 never clicks a link.** T-06 only reads the attributes, so no real new tab is opened.
> - **AC-07 tests one link.** Only `#projects` is clicked.
> - **AC-08 misses three things.** The privacy text in the Contact section is not checked. Addresses are not checked. The phone pattern is checked in the EN text only.
> - **AC-09 checks only the lang attribute.** T-10 does not check that the visible text is Russian.
> - **AC-10 is weak.** T-11 only checks the first Tab stop: it must be a `#` link with a non-`none` outline. A box-shadow focus style would fail it. It does not check that all controls can be reached.
> - **Alt text is checked on nothing.** `src/index.html` has no `<img>`, so the alt part of T-12 passes on zero elements.
> - **The viewport tag is only checked for presence.** T-15 does not check `width=device-width`.
> - **T-18 does not test Kazakh at 375 px.** Its message says it does, but it only checks scroll in the final EN state.
> - **HTTPS is not tested on the live site by default.** The default run uses `http://127.0.0.1`. There is no check that HTTP redirects to HTTPS, and no mixed-content check on the deployed URL.
> - **Not covered at all:** colour contrast of 4.5:1 or more (NFR-02) and private photos (NFR-03).
> - **Console errors are only partly collected.** T-21 listens on the first page only.
> - **Everything runs in emulation.** No real device is tested.
>
> ### 3. Manual tests on a real phone (deployed URL)
> 1. **M-01 HTTPS.** Type `http://<site>` into the address bar. It should redirect to `https://`, show the padlock, and give no mixed-content warning.
> 2. **M-02 Languages (AC-01, AC-02, AC-09).** Tap KK, then RU, then EN. Every heading, menu item, button and the tab title should change, and Kazakh letters (әғқңөұүі) should display correctly. Choose RU, close the browser, reopen the site: it should open in Russian.
> 3. **M-03 Layout at 375 px (AC-06).** Use portrait mode in each language. There should be no sideways swipe, and the menu and language buttons should be visible and easy to tap. Repeat in landscape.
> 4. **M-04 Mobile menu (AC-07).** Open the menu and tap each of the section links in turn. Each time the page should scroll to that section, the heading should not be hidden under the header, and the menu should close.
> 5. **M-05 Contact and projects (AC-05, AC-08).** Read the Contact section. It should show a contact link and a privacy note, with no phone number or address. Tap the email link: the mail app should open. Tap each project link: it should open over HTTPS in a new tab, and Back should return to the site.
>
> Relevant files: `/home/claude/tsis01-24B031714/tests/site_check.py`, `/home/claude/tsis01-24B031714/docs/requirements.csv`, `/home/claude/tsis01-24B031714/docs/tests.csv`, `/home/claude/tsis01-24B031714/src/index.html`

## Output used
Traceability table AC → tests; gap list; manual test cases M-01..M-05 (used in docs/04_testing.md for the person-to-person test).

## Problems found
- Agent claimed `docs/tests.csv` is empty – true at that moment (it was filled afterwards from the real run).
- Some gaps (real new-tab click, contrast measurement) were judged lower priority because of the deadline.

## Changes made
- T-01 now compares every `[data-i18n]` text between EN and KK (AC-01).
- T-03 checks `aria-pressed` on every button.
- T-15 checks `width=device-width`.
- T-18 records horizontal scroll separately for kk and en at 375 px.
- Manual tests M-01..M-05 added to `docs/04_testing.md`.

## Verification sources
Re-run of `python3 tests/site_check.py` (docs/evidence/test_run_final.txt); commit "test: strengthen AC-01, viewport and 375px checks".
