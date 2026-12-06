# Reflection (400-600 words)

## From first prompt to launch
My first prompt was not "make me a website". Before generating any code I wrote the requirements (10 functional, 7
non-functional, 8 user stories and 10 acceptance criteria) and a short design: one page, eight sections, a JavaScript
dictionary for three languages and strict rules such as no CDN, no inline scripts and no invented facts. The initial prompt
pointed the AI to these files, so the first version already had the required `data-testid` buttons, `data-section` blocks
and a working language switch. The biggest change between the first output and the launch was not the look of the site but
its quality: an automated test suite, an agentic code review and several accessibility and security fixes. I also
learned that the AI would happily fill in my major, school and achievements if I let it, so I kept explicit placeholders
until I could enter real data myself.

## What I verified
I did not trust the "it works" message from the generating agent. I wrote a Playwright script with 21 checks and ran it
against the local site. The first run had five failures. Three were real gaps (missing personal data), but two were mistakes
in my own test script – one looked for `article` elements that did not exist, the other pressed Tab after a click, so focus
did not start at the top. A debugging exchange with the AI found both root causes, and I confirmed them by re-running the
suite. A separate testing agent showed that my AC-01 test was weak because it only looked for one Kazakh letter; I changed
it to compare every translated element. The review agent found ten issues. I checked each one before deciding: the clipped
focus ring was real (I took a screenshot after the fix), the accessible names really did not contain the visible "KK"/"Menu"
labels, and the reveal animation really hid content in print. I rejected the suggestion to remove the English fallback text,
because it is a deliberate design decision for visitors without JavaScript, and I only partly applied the security-header
advice, because HSTS on a shared free-hosting certificate I do not control could lock visitors out. After uploading to InfinityFree I tested the
live HTTPS site on my phone (M-01…M-05, all passed) and found one real deployment bug: I had created the folders as
`Css` and `Js`, and because the server is case-sensitive the page loaded without styles until I renamed them. My brother then
repeated the checks on his own phone and found no further problems.

## Remaining limitations
- The site is one long page, so each language does not have its own URL, which is not ideal for search engines.
- Without JavaScript only the English version is visible.
- Security headers such as HSTS and `frame-ancestors` cannot be fully controlled on free InfinityFree hosting; CSP is set by a meta tag.
- Automated tests ran only in Chrome; only Safari on iPhone was checked manually (no Firefox check).
- InfinityFree shows its own browser check on the first visit and may be slower than paid hosting.
- Kazakh texts were drafted with AI help and reviewed by me, but a native-level editor could still improve the style.

## Next improvement
The next step is to give each language its own URL (`/kk/`, `/ru/`, `/en/`) generated from the same dictionary by a small
build script, add `hreflang` links, and run the Playwright suite automatically on every push with GitHub Actions against
the deployed site. I would also add a projects page with screenshots of my 3D videos and the Smart Campus project once I am
sure every image is mine to publish.
