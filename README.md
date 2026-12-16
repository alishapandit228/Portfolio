# Alisha Pandit · Developer Portfolio

A personal developer portfolio with an orbital visual identity: charcoal surfaces, lavender typography, a restrained cyan glow, and Alisha’s real portrait. The site introduces verified software projects, experience, learning and credentials without invented metrics or deployment claims.

![Dark desktop homepage](docs/screenshots/desktop.webp)

[Mobile](docs/screenshots/mobile.webp) · [Light theme](docs/screenshots/day.webp)

## Architecture

The existing **FastAPI + Jinja** application remains in place. Public pages are server-rendered; CSS and small vanilla JavaScript modules provide navigation, motion and native project dialogs. React/Three.js remain optional, lazy-loaded enhancements inside the expandable original workspace. There is no Next.js migration and no new runtime dependency.

## Run locally

Use Python 3.12:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r backend/requirements.txt
python -m uvicorn backend.main:app --reload
```

On PowerShell, activate with `.\.venv\Scripts\Activate.ps1`. Open http://localhost:8000. The default local database is SQLite.

With Node 22, build the existing self-hosted fonts and optional scenes:

```sh
cd frontend
npm ci
npm test
npm run build
cd ..
```

Restart the server after the first frontend build. For PostgreSQL, Nginx and production configuration, see [deployment instructions](DEPLOYMENT.md). Existing Docker and Render entry points are retained. Pushing a commit does not establish that a live deployment succeeded.

## Explore

- Portrait-led hero with the requested role rotation and a pause control.
- About, original interactive workspace, four project cards/dialogs/full case studies, leadership, skills, earned credentials, GitHub activity and contact.
- Custom geometric AP monogram in the header, portrait caption, footer, contact panel and browser icon.
- Fixed glass navigation, a mobile menu, dark/light/auto themes and back-to-top navigation.
- Keyboard-accessible native dialogs with Escape dismissal and focus restoration. Links and full case studies remain usable without JavaScript.
- One small violet dot cursor with a hover state; native pointers on touch devices and with reduced motion.
- Reduced-motion support and an honest fallback when external GitHub data or email delivery is unavailable.

The verified project is **Resolve – AI Resume Analyzer**; no RESQ Grid project was substituted without evidence. DeployHub is a local platform, LabQuest’s secure sandbox acceptance is pending, and Arogya Caller’s source stays unlinked.

## Maintain content and résumé

Edit `content/portfolio.json` for shared facts, project descriptions and résumé bullets. The one-page résumé opens directly as a full-window inline PDF at `/resume` in a new tab, with `#view=Fit` requesting whole-page fitting. `/resume/download` serves the same PDF as an attachment. Static previews link directly to `media/resume.pdf`, without an HTML or iframe wrapper. Install `reportlab>=4.4,<5` and run `python scripts/build_resume.py` to rebuild it. Review page count, extracted text and links after editing.

The optimized portrait is derived from the existing photograph; the original is retained. `python scripts/social.py` creates the self-hosted social card. No generated or substitute portrait is used.

Blog promotion appears only when an actual article is published. The contact form appears only when `SMTP_HOST`, `MAIL_FROM` and `MAIL_TO` are configured; credentials remain server-side and delivery requires verification. Otherwise, visitors get a working email action. A backend `GITHUB_TOKEN` enables the contribution calendar; public REST statistics use the existing cached service and honest error states.

## Validation

```sh
python -m pytest -q tests/test_app.py
cd frontend
npm test
npm run build
cd ..
CHROME_PATH=/path/to/chromium BASE_URL=http://localhost:8000 python tests/browser.py
```

The browser suite requires Playwright and Chromium. The package has no separate lint command; the production build includes TypeScript checking. See [actual verification results](TEST_REPORT.md), [design/accessibility decisions](DESIGN_GUIDELINES.md), [content evidence](docs/CONTENT_EVIDENCE.md), [security](SECURITY.md) and [deployment](DEPLOYMENT.md).

## Immutable interactive previews

A successful **Build interactive portfolio preview** run publishes the reviewed static files to `portfolio-preview`, then records the full published commit SHA. Its summary contains the exact browser-tested preview URL. Use that revision URL when reviewing or sharing a build; the mutable branch URL can continue serving an older CDN-cached response.

Every export has a `preview-manifest.json` binding the source revision to SHA-256 hashes and byte lengths for all public files. Verification checks that manifest and every served file, then tests the new hero, portrait, theme, project interactions/pages, résumé and mobile navigation in Chromium. HTTP success alone is insufficient. Bounded retries handle propagation; cache headers and a branch-alias comparison are logged for diagnosis. A failed content or browser check still fails the workflow.

Preview verification screenshots and the successful URL/source result are saved as the `preview-verification` workflow artifact. This does not change the production deployment mechanism.
