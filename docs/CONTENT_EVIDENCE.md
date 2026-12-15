# Content evidence and maintenance

The owner confirmed the existing résumé PDF is current. Education values are preserved: CGPA 7.54, Class XII 70%, Class X 82%. No newer official transcript was supplied. The owner confirmed both OCI 2025 Foundations Associate and IBM AI Fundamentals; certificate IDs and completion dates were not supplied.

Thiranex title, dates and certificate ID come from the original résumé. No task documentation was available, so no duties, technologies or impact metrics were added.

Project implementation review (public repositories):
- [DeployHub](https://github.com/alishapandit228/DeployHub/tree/239dc6f247a5b6dd5ded12fadaf792d9b8c61863)
- [LabQuest](https://github.com/alishapandit228/LabQuest/tree/af5d76da7c50018df62c4d24e343f257bd40ce9f)
- [ai_resume_analyser](https://github.com/alishapandit228/ai_resume_analyser/tree/10103a469c4a2728ccc57f4cf700edcdd0a0fe53)

DeployHub: README, worker/tasks.py and worker/source.py confirm BuildKit builds, deployment states, candidate health checks and Caddy routing.
LabQuest: README, backend/app/api/routes/portal.py, services/assignments.py, services/sandbox.py and tests confirm portal/attendance/grading code; live sandbox acceptance remains pending per its README.
Resolve: app/services/parser.py, matcher.py and ats.py confirm PDF/DOCX parsing, TF-IDF and weighted rules. Scores are heuristic, not an employer ATS result.
Arogya Caller: accessible README and code were checked for local LLM, role-based collection, browser voice, transcription and speech-output support. Only a high-level description is published. No source link, code excerpts, credentials or confidential details are included. Real-device/model acceptance remains pending. Individual contribution wording is based on that résumé, supported by the owner's project repositories; team contribution history was not independently audited.

## Rebuild the résumé

Install `reportlab>=4.4,<5` in a local Python environment, then run `python scripts/build_resume.py`. Shared facts, skills and project order come from content/portfolio.json. Project résumé bullets live in each project’s resume_bullets field in the shared JSON for consistent one-page formatting. Check the PDF remains one page, extractable and readable after edits. Fonts are embedded from ReportLab's bundled Vera family. The public view and download both use frontend/public/media/resume.pdf.

## Publishing

Blog promotion and its dock link appear only when a real article is published. Direct blog routes remain supported. The contact form is disabled until SMTP_HOST, MAIL_FROM and MAIL_TO are configured; use a TLS-enabled SMTP service with backend-only credentials and verify actual delivery before relying on it. Email and LinkedIn links use owner-supplied addresses. No public live project deployments are claimed. Verified certification names appear on the résumé and in a compact About credentials list; the removed certificate gallery stays removed.

## SDE positioning review

The latest SDE request supersedes the earlier cloud-first headline. The cloud artwork, tagline, contact handling, single cloud cursor, existing roles, achievement and accurate education values are preserved.

C++ practice is supported by the public [DSA repository](https://github.com/alishapandit228/dsa), including map-based Two Sum and binary search in a rotated array. No solved-problem count or performance claim is added. Python/FastAPI, React, SQL/PostgreSQL and local Docker usage are supported by project implementation. Java remains basic familiarity. OOP/DBMS are labelled familiarity; OS and Computer Networks are learning areas. Kubernetes, Terraform and AWS are not added.

The accessible DeployHub, LabQuest and Resolve main revisions still match those linked above. Arogya’s source stays unlinked at the owner's request, regardless of connector visibility. This task changes presentation in the portfolio repository only; it does not modify or claim to revalidate those projects' runtimes.

## Full visual redesign

Reviewed the reference portfolio’s current Next.js source, active markup, header, global styles and browser interactions for inspiration. This portfolio retains its own FastAPI/Jinja architecture, content, local SVG icons and newly written design system. No reference source/assets were transplanted.

The existing portrait was encoded as a 900px WebP (59,462 bytes versus roughly 2 MB) for the hero; its original photograph is retained. The JSON changes only the portrait URL. The one-page résumé PDF and all existing project facts, roles, dates and grades remain unchanged. Native dialogs and standalone pages share one Jinja case-study partial.

The latest request explicitly restores a concise earned-certification section, superseding the older request to remove the certificate gallery. No certificate scans, unverified links or IDs are invented. The portfolio continues to use Resolve; no RESQ Grid facts were found in its existing content.
