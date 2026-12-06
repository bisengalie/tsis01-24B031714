# Content, privacy and ethics (T2)

## Content inventory (kk, ru, en)
All texts live in `src/js/i18n.js`; each key exists in all three languages (verified by automated test T-13).

| Section (`data-section`) | Content | kk | ru | en | Source / owner |
| --- | --- | --- | --- | --- | --- |
| intro | Name, year of study, interests | ✓ | ✓ | ✓ | Author (own text, AI-assisted wording) |
| education | KBTU, major, previous high school | ✓ | ✓ | ✓ | Author |
| subjects | 4 selected courses + descriptions | ✓ | ✓ | ✓ | Author, based on own coursework |
| activities | Hobbies, extracurricular, achievements | ✓ | ✓ | ✓ | Author |
| projects | 4 projects, GitHub link | ✓ | ✓ | ✓ | Author |
| plans | Study and career plans | ✓ | ✓ | ✓ | Author |
| contact | Email + GitHub link | ✓ | ✓ | ✓ | Author |
| privacy | Privacy statement | ✓ | ✓ | ✓ | Author |
| UI | Nav labels, buttons, aria-labels, title, meta description, 404 | ✓ | ✓ | ✓ | Author |

### Media and external items
| Item | Source | Owner | Notes |
| --- | --- | --- | --- |
| "YB" monogram avatar (inline SVG) | Generated with Claude | Author | No photo of the author or others |
| `favicon.svg` | Generated with Claude | Author | |
| Fonts | System font stack | – | No external font files |
| Photos, certificates, icons from other sites | – | – | **None used** |

## Public / private / omitted
| Personal detail | Class | Reason |
| --- | --- | --- |
| Full name | public | Needed to identify the portfolio |
| University (KBTU), major, year of study | public | Required content |
| Previous high school (name, city) | public | Required content; no class/teacher names |
| Selected courses | public | Required content, without grades |
| Projects, hobbies, plans | public | Required content |
| Email for contact | public | Chosen contact method |
| GitHub profile | public | Evidence of skills |
| Student ID | omitted from website | Private identifier (only used in repo name required by the course) |
| Phone number, home address | omitted | Private, forbidden by the brief |
| Grades, GPA, transcripts, documents | omitted | Forbidden by the brief |
| Photos of the author / other people | omitted | Not needed; avoids consent issues |
| Client names of personal video business | omitted | Third-party information |

## Permissions
No information or photographs about other people are published, so no third-party permission was required.

## Risk assessment: oversharing, copyright, false claims, bias, account security
| Risk | Assessment | Mitigation |
| --- | --- | --- |
| Oversharing | Medium – personal portfolio invites too much detail | Classification table above; no phone/address/ID/grades; nothing behind a login |
| Copyright | Low | No third-party images, fonts or code; all generated assets owned by author; LICENSES.md |
| False claims | Medium – LLMs tend to invent awards and numbers | Prompt explicitly forbade invented achievements; every sentence reviewed; achievements kept modest and verifiable |
| Bias in generated text | Low–medium – generic "passionate developer" tone, uneven quality of Kazakh text | Wording reviewed; kk/ru texts checked by author; neutral tone |
| Account security | Medium – GitHub and InfinityFree accounts | Strong unique passwords, 2FA on GitHub, no credentials in repo/history, hosting password never shared |

## Contact method
Email link (`mailto:`) and a GitHub profile link. No contact form (no personal data is collected or stored),
no phone number, no messenger number, no address.
