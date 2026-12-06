# Requirements baseline (T1)

All requirement IDs are defined in [`requirements.csv`](requirements.csv) (10 FR, 7 NFR, 8 US, 10 AC).

## Target audience
- KBTU teachers and the TSIS #01 grader (primary).
- Potential internship employers and recruiters in Kazakhstan.
- Classmates and visitors who prefer Kazakh, Russian or English.

## User goals
- Quickly understand who the student is, where he studies and what he can do.
- Read the whole site in their own language (kk / ru / en) on a phone or a laptop.
- Find projects and a safe way to contact the student without seeing private data.

## Scope
- One static, responsive, three-language single-page website with eight content blocks:
  intro, education, subjects, activities, projects, plans, contact, privacy (+ 404 page).
- Hosted on an InfinityFree free subdomain over HTTPS.
- Full engineering evidence in this repository (requirements, design, tests, AI workflow, review, deployment).

## Constraints
- Free tools only: InfinityFree hosting and subdomain, free AI tokens, no paid subscriptions or domains.
- Static files only (InfinityFree free plan), no build step, no external CDN or fonts.
- Hard deadline: 6 December 2026, 23:59 (UTC+5). Work is individual.
- Public repository: no secrets, no personal identifiers.

## Risks
| ID | Risk | Mitigation |
| --- | --- | --- |
| RK-01 | AI generates false or exaggerated claims | Content limited to facts given in the prompt; every text reviewed by the author |
| RK-02 | Poor Kazakh machine translation | Author reviews kk/ru texts; consistent keys in one file |
| RK-03 | Oversharing personal data | Privacy classification in `02_content_privacy.md`; no phone/address/grades |
| RK-04 | InfinityFree limitations (anti-bot JS check, no custom headers) | Static site, CSP via meta tag, manual checks in a real browser |
| RK-05 | Running out of time before deadline | Small scope, single page, prioritised backlog |

## Exclusions
- No authentication / login, no private area, no database, no contact form (no input to attack).
- No photos of people, no certificates or documents.
- No additional languages beyond kk / ru / en.

## Backlog and iterations
| Priority | Item | Requirements | Iteration |
| --- | --- | --- | --- |
| 1 | Page skeleton with 8 sections and semantic HTML | FR-02..FR-08, NFR-07 | 1 |
| 2 | Three-language switcher with data-testid buttons | FR-01, AC-01, AC-02 | 1 |
| 3 | Content in kk / ru / en reviewed by author | FR-02..FR-08, NFR-06 | 1 |
| 4 | Responsive layout, no horizontal scroll at 375 px | NFR-01, AC-06 | 1 |
| 5 | Mobile menu button with aria-expanded | FR-10, AC-06, AC-07 | 2 |
| 6 | Remember language, update html lang | FR-09, AC-09 | 2 |
| 7 | Accessibility pass (skip link, focus, contrast) | NFR-02, AC-10 | 2 |
| 8 | Security pass (CSP, HTTPS links, no inline JS) | NFR-04 | 2 |
| 9 | Automated tests + agentic review + fixes | all AC | 2 |
| 10 | Deployment to InfinityFree and launch checks | Definition of done | 2 |

**Iteration 1** (6 Dec 2026, first part): requirements, design, first AI-generated version (items 1–4).
**Iteration 2** (6 Dec 2026, second part): mobile menu, language memory, accessibility/security, tests, agentic review, deployment (items 5–10).

What changed after supervision checkpoints is recorded honestly in [`08_checkpoints.md`](08_checkpoints.md).
