# Verification report

**Application under test:** 2edbf52ac663f4aef994cf5c323ae49479f6419f. The final report commit changes documentation only.

## Checks

| Check | Method and scope |
|---|---|
| Backend | Nine Pytest groups for public routes, custom 404, metadata and privacy, authentication, CSRF, login limiting, contact handling, publishing, asset fixtures and GitHub contracts/cache |
| Frontend | Locked npm install, Vitest and React Testing Library fallback test, TypeScript type check and Vite production build |
| Live GitHub | Profile, repository statistics, languages, recent activity and GraphQL contribution calendar available during hosted integration test |
| Containers | Docker Compose built the multi-stage application, started PostgreSQL, applied Alembic migration, waited for Nginx and confirmed /api/health |
| Browser | Chromium desktop and mobile navigation, theme persistence, boot skip/replay, workspace, skills, project routing, blog search, narrow viewport and reduced-motion fallback |
| Admin | Real browser login against PostgreSQL, date-filtered traffic report, accepted contact count and logout. API tests cover unauthorized reads and cross-origin writes |
| Email | Browser form submission accepted by SMTP and present in Mailpit; unit tests cover missing configuration and service failure |
| Accessibility | Automated Lighthouse homepage audit, keyboard-focused object selection, named controls, reduced motion and responsive layout. Manual assistive-technology testing was not performed |
| Secrets | Searched tracked filenames and content for environment files, private keys and common token formats. Git ignores local database, credentials and generated dependencies |
| Dependencies | pip-audit of backend requirements and npm audit of production packages |
| Assets | SVGs parsed, JSON validated, résumé fixture downloaded, certificate PDF/image branches rendered, desktop/mobile/night screenshots inspected |

Run locally with `python -m unittest discover -s tests -p test_app.py`, then `npm ci && npm test && npm run build` in frontend. For the complete multi-service suite, the authoritative commands live in .github/workflows/verify.yml.

## Fixes found by testing

- A desktop screenshot captured the hero reveal after a reload. The entrance now runs in the first-visit window only and ends when skipped.
- Enabling Mailpit exposed an address collision with Nginx. A dedicated dynamic subnet range now excludes the trusted fixed proxy address.
- Single hosted Lighthouse performance measurements ranged from 74 to 99. The mobile layout now defers below-fold sections, removes expensive mobile compositing and throttles scroll work. CI collects three independent navigation measurements per run.

## Measurement limits

Hosted Chromium tests run against the production Compose stack on localhost. Lighthouse uses a simulated mobile network and CPU. Real-user latency, search indexing, SMTP delivery to a production inbox, uptime, the chosen hosting environment and assistive-technology compatibility require verification after deployment. The CI token is ephemeral; production needs its own GitHub credential for the calendar.

## Final results

All verification steps passed in [GitHub Actions run 45440661689](https://github.com/alishapandit228/girl-in-the-cloud/actions/runs/45440661689). Nine backend tests and the React fallback test passed. The dependency audit gates passed.

| Mobile Lighthouse metric | Run 1 | Run 2 | Run 3 | Median |
|---|---:|---:|---:|---:|
| performance | 98 | 98 | 98 | 98 |
| accessibility | 100 | 100 | 100 | 100 |
| best-practices | 100 | 100 | 100 | 100 |
| seo | 100 | 100 | 100 | 100 |
| first-contentful-paint (ms) | 1825 | 1830 | 1833 | 1830 |
| largest-contentful-paint (ms) | 1900 | 1905 | 1908 | 1905 |
| total-blocking-time (ms) | 0 | 0 | 0 | 0 |

Render launch configuration: parsed the blueprint, verified the single Free instance, checked shell syntax, and exercised startup with stand-in migration/server commands. Verified PostgreSQL driver selection, TLS parameter preservation, platform URL, port, version and rejection of invalid database URLs. Nine backend test groups passed locally. A live Render service and production mailbox have not been verified.

## Personal portfolio verification

Verified the existing ALISHA PANDIT hero and metadata, IEEE ITS Student Branch Vice Chair, Google Student Ambassador (GID: 18447), HackBite 4.0 Top 5 Finalist hosted by Global Institute of Technology, and absence of the Certificates section/navigation. These content changes were already present on main.

- Backend: 9 tests and 13 subtests passed.
- Frontend: Vitest passed; TypeScript and Vite production build passed (existing large chunk advisory).
- Chromium browser suite passed, including actual résumé popup/PDF checks, single cloud cursor/native-pointer suppression at 1440px and 650px, reduced-motion fallback, project navigation, themes, desk controls and mobile layout.
- Public pages checked at 320, 390, 650, 768 and 1440px: no horizontal overflow, failed asset requests or browser exceptions; homepage internal links and navigation anchors resolved. Desktop/mobile screenshots visually reviewed.
- Static preview export passed after removing its obsolete certificates lookup.

Touch and reduced-motion visitors retain native pointer behavior. Embedded PDF documents use their native viewer pointer. SMTP delivery and owner authentication were not re-tested in this local pass; existing backend tests cover their handlers.

## Cloud internship résumé and portfolio revision

- Backend: 10 tests and 13 subtests pass, covering missing SMTP configuration, validation, delivery failure, owner authentication, project pages, hidden empty blog and recruiter content.
- Frontend: Vitest passes; TypeScript and Vite build pass. Existing optional Three.js chunk size advisory remains. No separate lint command is configured.
- Chromium: desktop/mobile interaction suite passes, including actual new-tab résumé and valid PDF download, custom cursor, themes, navigation, learning controls and disabled unconfigured contact form.
- Public route/asset audit: 320, 390, 650, 768 and 1440px; no horizontal overflow, failed HTTP responses or uncaught browser exceptions. Homepage internal links and navigation anchors resolve.
- Résumé: single page, embedded fonts, selectable text and clickable contact/project links; rendered and visually reviewed. Education retained at CGPA 7.54, Class XII 70%, Class X 82%.
- Actual external SMTP delivery is not configured or claimed. The backend's local/mocked delivery and failure behavior are tested. LinkedIn/email addresses come from the owner; authenticated LinkedIn profile availability is not independently tested.

The Cloud workspace became read-only during final verification. The same modified checkout was copied to temporary memory storage to complete testing and publish through the authorized GitHub integration. No unrelated repository was created.

## SDE internship revision

Verified against main commit 213eafae7a78fe14d100c62f791fab758081f3fd before editing. The preserved checkout matched every tracked GitHub blob. Rechecked public DeployHub, LabQuest and Resolve revisions and C++ DSA examples; reviewed accessible Arogya voice and role workflow support without publishing its source/link.

- Backend: 10 tests and 13 subtests pass.
- Frontend: existing Vitest test passes; `npm run build` passes TypeScript `tsc --noEmit` and Vite build. The pre-existing optional Three.js chunk-size advisory remains; no lint command is configured.
- Browser suite passes: desktop/mobile navigation, cloud cursor, themes, 3D toggle, interactive skill/desk controls, actual résumé popup and PDF loading, disabled unconfigured contact form.
- Layout/asset audit passes at 320, 390, 650, 768 and 1440px across the homepage, blog, résumé, status and four project pages. No horizontal overflow, failed requests or uncaught browser exceptions; homepage navigation anchors and internal links resolve.
- Updated PDF: one page, embedded fonts, selectable/extractable text and six correct URI annotations (email, GitHub profile, LinkedIn, three public project sources). No Arogya source link. Final PDF, desktop, mobile and social preview visually inspected. README screenshots refreshed.
- Contact email links use the owner's verified address; SMTP credentials are still absent, so actual external mail delivery is not claimed. LabQuest secure sandbox and Arogya real-device validation remain project acceptance tasks, not portfolio test results.
- Reviewed the Git diff against the verified previous checkout. Preserved name branding, soft aesthetic, cloud cursor, new-tab résumé, privacy behavior, verified education/roles/achievements and hidden empty blog. Project résumé bullets now live in shared JSON rather than a duplicate builder dictionary.

The selected workspace remains read-only. Tests and builds used the same existing repository in temporary memory storage with unchanged dependency versions and writable Vite caches. Publication uses the authorized GitHub integration; no new remote repository is created.

## Full Alisha Pandit redesign

Baseline: main commit 2cf5e67c8846ac6452faf40271642155f66e5e5b, including its glassmorphism polish. Reviewed both repositories’ active structure/markup/styles/scripts. The actual backend is FastAPI/Jinja, not Flask; it is preserved. No Next.js migration, reference-code transplant or new runtime dependency.

- Backend: 10 tests and 13 subtests pass, including public/admin routes, authentication, privacy, contact delivery/failure handlers, content and GitHub contract/caching.
- Frontend: Vitest passes. Production TypeScript/Vite build and relative-base preview build pass. `node --check` passes for all browser scripts. Existing optional Three.js chunk-size advisory remains; there is no separate lint script.
- Browser suite passes: four native dialogs, focus trapping/restoration, Escape, single cursor inside dialogs and across viewport sizes, animated-role pause, theme persistence, mobile menu, original interactive workspace, no-JavaScript case-study fallback, résumé popup/view/download, contact fallback and GitHub calendar/error rendering. Test fixtures are not persisted as portfolio statistics.
- Responsive route/asset audit passes at 320, 390, 650, 768, 1024 and 1440px across home, résumé, blog, status, admin and all four case studies. No horizontal overflow, duplicate IDs, broken internal anchors, missing static resources or uncaught browser exceptions.
- Main text palette contrast ranges from 7.50:1 to 16.38:1 in dark mode and 5.45:1 to 14.10:1 in light mode. This is a targeted palette check, not a claim of full assistive-technology certification.
- Portrait: the same existing photograph encoded as a 900px WebP, 59,462 bytes (original approximately 2 MB retained). Final hero, all lower sections, narrow mobile layout, light theme and social card visually reviewed.
- Résumé PDF unchanged. Rebuilt separately from the same shared JSON: one page, identical extracted content; view/download return the same PDF bytes.
- Static export tested under /preview-output/: navigation, native dialog, theme, project page, résumé iframe/download and assets pass. Updated the existing preview workflow selectors/verification text and exporter to include redesign.js and map résumé downloads correctly.
- The local live GitHub endpoint returned 503 because upstream access was unavailable. The truthful fallback/profile link works. Calendar rendering is verified using isolated test data; a server-side GITHUB_TOKEN is needed for live calendar data. SMTP delivery is not configured; the UI uses a working email action rather than a disabled form.

The selected workspace remains read-only. Work and verification used the same repository in temporary memory storage. Publication uses the authorized integration; no new repository is created. No live deployment is claimed by these results.


## Personal identity and cursor update

- Removed the previous portfolio brand from the header, footer, hero caption, browser title, sharing image generator and current identity documentation. Repository URLs and deployment resource names are retained for compatibility.
- Removed the previous internship entry from shared content, the site and the generated résumé; IEEE/Google leadership and HackBite achievement remain in a responsive two-column layout.
- Replaced the cloud-shaped cursor with one 8px violet dot and a 13px interactive hover state. Pointer events remain disabled on the cursor; native fallback remains on touch, reduced motion, blur and embedded documents.
- Backend and preview unit tests: 20 passed, 16 subtests passed. Frontend Vitest: 1 passed. TypeScript check and Vite production build passed; existing optional Three.js chunk-size warning remains.
- Chromium regression suite passed: project dialogs/focus, one cursor at 1440px/650px, résumé popup/download, themes, original 3D controls, project navigation, contact fallback, mobile menu, overflow and no-JavaScript fallback. No page errors or broken assets in the suite.
- Additional browser check passed for violet color, hover sizing, non-intercepting pointer behavior and desktop reduced-motion fallback. Desktop/mobile leadership layouts and the updated hero were visually inspected. Documentation screenshots refreshed.
- Rebuilt and visually inspected the résumé: one A4 page, selectable text, six URI annotations, CGPA 7.54 retained, removed internship absent.
- Initial local browser run began before the frontend assets existed; restarting the server after the build resolved its missing optional-scene route. The full rerun passed.
- Git diff reviewed; backend routes, real project links and existing preview integrity checks preserved. Production deployment is not asserted by these local checks.


## AP monogram and full-window résumé

- Replaced every cloud branding icon (header, portrait caption, footer and contact panel) with a custom geometric AP monogram. Updated the SVG sprite, new dedicated browser icon and legacy favicon. Refreshed documentation screenshots. The violet dot cursor remains unchanged.
- `/resume` now serves the same PDF directly with `application/pdf` and inline Content-Disposition. Every résumé link retains `target="_blank"` and `rel="noopener noreferrer"`; no portfolio wrapper or iframe remains. `#view=Fit` requests that the PDF viewer fit the whole page. Download behavior, path validation and privacy-aware view tracking are preserved.
- The static exporter maps résumé links directly to `media/resume.pdf`. Preview integrity validation now requires the AP monogram and icon sprite alongside the PDF, and checks the actual direct-PDF popup. All-file hash verification is retained.
- Backend/preview tests: 20 passed and 16 subtests passed. Frontend test: 1 passed. TypeScript and production Vite build passed; existing optional-scene chunk-size warning remains.
- Full app Chromium suite passed, including the actual new résumé tab, PDF bytes/download, dialogs, violet cursor, desktop/mobile layouts, navigation and no-JavaScript fallback. Separately tested the relative-base static export: AP branding, direct PDF popup, all four project pages, mobile navigation, no browser errors and no broken assets passed.
- Visually inspected desktop/mobile AP branding and the résumé in its own browser tab; the portfolio remains in the original tab. Production deployment is not inferred from local tests.

- Hosted CI initially used Chromium headless shell, which does not support direct PDF viewing. Switched browser suites to full Chromium (`channel="chromium"`), wait for PDF network completion instead of an HTML load event, and require the visible native PDF viewer in its extension frame. PDF URL, one-tab popup, no site iframe, MIME type and exact-byte checks remain mandatory.
