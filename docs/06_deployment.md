# Deployment and launch (T8)

## Hosting platforms (all must use HTTPS)
| Platform | Use | URL | HTTPS |
| --- | --- | --- | --- |
| InfinityFree (free plan, free subdomain) | Website hosting | https://yerassyl.free.nf | yes – automatic system-wide SSL for free subdomains |
| GitHub | Public source repository | https://github.com/bisengalie/tsis01-24B031714 | yes |
| Claude (Anthropic) | Vibe-coding platform (no public project link) | https://claude.ai | yes |

No host, domain or subscription was bought.

## Public URL
https://yerassyl.free.nf

## Release tag
`v1.0` – the final commit SHA is given in the submission form (`git rev-parse v1.0`).

## Launch date
6 December 2026

## Screenshots
- Desktop, English (full page): `docs/evidence/desktop_en_full.png`
- Desktop, Kazakh / Russian: `docs/evidence/t01_kk_desktop.png`, `docs/evidence/t02_ru_desktop.png`
- Mobile 375 px, Russian + open menu: `docs/evidence/t07_mobile_ru.png`, `docs/evidence/t08_mobile_menu_open.png`
- Mobile 375 px, Kazakh (full page): `docs/evidence/mobile_kk_full.png`
- Deployed site on a phone: `docs/evidence/deployed_*.png` (taken after upload)

## Checks on hosted site
Upload steps: InfinityFree control panel → File Manager → `htdocs` → delete default `index2.html` → upload the files of `src/`
keeping the folders `css/` and `js/` and the `.htaccess` file → open the HTTPS URL.

After upload the author executed M-01 … M-05 on an iPhone against the hosted site in all three languages – all PASS;
defect D-01 (folder name case) was fixed. Results are in `tests.csv`.

## Hosting limitations
- InfinityFree shows a short JavaScript browser check ("aes.js") on the first visit; automated tools without JavaScript cannot fetch the page.
- HTTPS is provided by InfinityFree's automatic shared certificate for free subdomains (no own certificate can be installed).
- File Manager on the free plan cannot extract zip archives; files were uploaded one by one and folder names are case-sensitive.
- Custom HTTP headers (HSTS, `frame-ancestors`) are not guaranteed on the free plan; CSP is delivered via meta tag.
- Daily hit limits and inactive-account suspension apply on the free plan.
