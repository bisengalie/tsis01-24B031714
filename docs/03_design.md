# Design (T3)

## Sitemap and wireframes
- Sitemap: [`diagrams/sitemap.mmd`](diagrams/sitemap.mmd) (rendered: `diagrams/sitemap.svg`).
- Desktop and mobile low-fidelity wireframes: [`diagrams/wireframes.md`](diagrams/wireframes.md).

## UML diagrams (editable Mermaid source)
- Sequence diagram – language switching: [`diagrams/use_case.mmd`](diagrams/use_case.mmd).
- Component/class diagram – page structure: [`diagrams/components.mmd`](diagrams/components.mmd).

## Architecture and page structure
Static client-side website, no server code:

| File (in `src/`) | Responsibility |
| --- | --- |
| `index.html` | Semantic structure: `header`, `nav`, `main`, 8 `section[data-section]`, `footer`; English fallback text |
| `css/style.css` | All presentation: layout, responsive breakpoints, focus styles, animations, reduced motion |
| `js/i18n.js` | All texts in three languages (`window.I18N = {kk, ru, en}`) – content separated from presentation |
| `js/main.js` | Language detection/switching, mobile menu, scroll reveal |
| `404.html` | Friendly error page with link back home (graceful failure) |
| `favicon.svg` | Monogram icon |

## Navigation
Sticky header with anchor links to each section. At ≤ 760 px the links collapse behind a menu button
(`data-testid="menu"`, `aria-expanded`); choosing a link closes the menu. Language buttons stay visible on all widths.
A skip link jumps to `main`.

## Language switching
Buttons `data-testid="lang-kk|lang-ru|lang-en"`. `main.js` replaces the text of every `[data-i18n]` element and attributes from
`[data-i18n-attr]`, then sets `<html lang>`, `document.title`, meta description and `aria-pressed`. Initial language: value saved in
`localStorage` → browser language (kk/ru) → English. All three dictionaries have identical keys (checked by an automated test).

## Storage
No database or server storage. Only the chosen language code is saved in the visitor's own `localStorage`
(wrapped in `try/catch`, so the site still works if storage is blocked). Source files are backed up in the public GitHub repository.

## Design decisions and trade-offs
| ID | Decision | Alternatives | Trade-off |
| --- | --- | --- | --- |
| DD-01 | One page with 8 sections instead of 8 separate pages | Multi-page site, one file per language | + one place to switch language, fast, easy to upload to InfinityFree; − long page, a single URL per language is not possible (no SEO per language) |
| DD-02 | Client-side JS dictionary (`i18n.js`) instead of three static HTML copies | `/kk/`, `/ru/`, `/en/` folders or PHP | + no duplicated markup, keys guaranteed consistent; − without JS only English is visible (accepted: English fallback is shown) |
| DD-03 | Plain CSS, no framework, no CDN | Bootstrap / Tailwind via CDN | + < 200 KB, no external requests, strict CSP possible; − more hand-written CSS |
| DD-04 | No contact form, mailto link only | PHP form on InfinityFree | + no input validation / spam / data storage risk; − visitor needs a mail client |

## Reused components
No third-party code, fonts, icons or images are reused. Everything in `src/` was generated with Claude and reviewed/edited by the author.
See [`../LICENSES.md`](../LICENSES.md).
