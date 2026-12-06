You are the AI coding assistant for my TSIS #01 personal website (KBTU, Software Engineering). Generate the FIRST VERSION of the website from the requirements and design below. Write the files directly to disk in /home/claude/tsis01-24B031714/src/ : index.html, css/style.css, js/i18n.js, js/main.js, 404.html, favicon.svg. Do not create any other files and do not touch anything outside src/.

## Context
- Owner: Bissengali Yerassyl (Ерасыл Бисенгали), 3rd-year student at Kazakh-British Technical University (KBTU), Almaty, admitted 2024.
- Hosting: InfinityFree free subdomain, static files uploaded to htdocs, HTTPS. No build step, no backend, no frameworks, no CDN, no external fonts/requests (use a system font stack).
- Requirements: see docs/requirements.csv in the repository (FR-01..FR-10, NFR-01..NFR-07, US-01..US-08, AC-01..AC-10). Read it before writing code.

## Design
- One main page (index.html) with sections in this order, each a <section> with the attribute data-section: intro, education, subjects, activities, projects, plans, contact, privacy. Sticky header with name/logo, nav links to sections, and three language buttons.
- Language buttons MUST have data-testid="lang-kk", data-testid="lang-ru", data-testid="lang-en" and aria-pressed. On mobile (<= 760px) the nav links collapse behind a button with data-testid="menu" and aria-expanded; the language buttons stay visible in the header.
- Language switching: js/i18n.js exports a single object window.I18N = { kk: {...}, ru: {...}, en: {...} } with identical keys. Elements carry data-i18n="key" (textContent) or data-i18n-attr="attr:key" for attributes (alt, aria-label, content of meta description). Switching sets document.documentElement.lang to kk/ru/en, document.title, meta description, and saves the choice in localStorage (wrapped in try/catch). Initial language: saved value, else navigator.language (kk/ru), else en. The HTML ships with English text as a no-JS fallback.
- Visual style: restrained, clean, inspired by karpathy.ai / mihaileric.com: white background, dark text, one accent colour (deep teal), max content width ~880px, cards for subjects and projects, subtle fade-in animation on scroll using IntersectionObserver, respects prefers-reduced-motion. Contrast >= 4.5:1. Visible :focus-visible outlines. Skip link "Skip to content". No horizontal scrolling at 375px.
- No photos of people. Use an inline SVG monogram "YB" as avatar (alt/aria-label set) and favicon.svg.
- Security: no inline scripts or inline event handlers (scripts via <script src defer>), add <meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; base-uri 'self'; form-action 'none'">, external links use target="_blank" rel="noopener noreferrer", only https:// links. No forms.
- <meta charset="utf-8">, viewport meta, meaningful <title> per language, meta description.

## Content (truthful; do NOT invent achievements, grades, awards, dates or numbers)
- intro: name, "3rd-year student at KBTU", interested in AI-assisted software engineering, computer networks and making 3D explainer videos.
- education: KBTU (Kazakh-British Technical University), Almaty, since 2024; major: [[MAJOR]]; previous high school: [[SCHOOL]]. Keep the [[MAJOR]] and [[SCHOOL]] tokens literally in all three languages — I will replace them.
- subjects (selected courses with 1-sentence descriptions): Software Engineering (AI-driven: requirements, design, testing, agentic review); Computer Networks (Cisco Packet Tracer labs: VLANs, inter-VLAN routing, VLSM, OSPF, device security); Data Mining (PCA, regression, classification, clustering, model evaluation); Basics of Information Systems (IS components, hardware, software, data governance, strategic value).
- activities: hobbies — creating 3D explainer short videos (cars, science) from licensed 3D models and motion graphics; short-form video content; extracurricular — running own content channels; achievements — say only "building and publishing my own projects" (no invented awards).
- projects: (1) Smart Campus Room Availability Checker — course project in AI-Driven Software Engineering, room availability checking with tests and an optional LLM "explain availability" feature; (2) Fenix AI — my small AI SMM tool that generates and publishes short videos for businesses; (3) NEURIX.kz — 3D explainer videos channel; (4) This website — vibe-coded with documented engineering process, link to the GitHub repository https://github.com/[[GITHUB]]/tsis01-24B031714 (keep [[GITHUB]] token).
- plans: deepen skills in software engineering and AI-assisted development, networks; grow my video/AI products into a real small business; get internship experience.
- contact: "The best way to reach me is email:" [[EMAIL]] as a mailto link (keep token) and GitHub link. No phone, no address.
- privacy: short statement — the site collects no data, uses no cookies or analytics, stores only the chosen language in the browser's localStorage, publishes no phone/address/grades/documents, contact me to remove anything.
- footer: "© 2026 Yerassyl Bissengali · Built with AI-assisted vibe coding · Hosted on InfinityFree".
- Write natural, correct Kazakh (with letters ә, ғ, қ, ң, ө, ұ, ү, һ, і) and Russian translations; all nav labels, buttons, aria-labels, title and meta description must be translated.

When done, reply with: the list of files created with sizes, and any assumptions you made.
