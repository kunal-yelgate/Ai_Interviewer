# Implementation Log

## 2026-12-11

### Repository and configuration
- Created a Next.js frontend and FastAPI backend monorepo structure.
- Added backend Pydantic settings, environment template, SQLite SQLAlchemy setup, private local storage configuration, CORS configuration, and health endpoint.
- Added frontend Next.js, TypeScript, Tailwind, and API client configuration.

### Security and data ownership
- Added password hashing and bearer-token authentication.
- Added a browser-specific guest session using `X-Guest-ID`.
- Added workspace ownership checks and user-scoped workspace queries.
- Added private resume storage and deletion of original and derived workspace records.
- Added upload MIME, extension, and 10 MB size validation.

### Resume flow
- Implemented PDF text extraction with PyMuPDF.
- Implemented DOCX extraction with python-docx.
- Added image-only PDF detection and a clear OCR-not-supported state.
- Added deterministic resume section and skill parsing.
- Added resume review, corrected JSON storage, and original extracted text preservation.
- Added resume deletion and workspace cascade cleanup.

### Job-match analysis
- Implemented role and requirement extraction.
- Implemented evidence excerpt mapping to resume text.
- Implemented the documented `Job Match Estimate` scoring weights.
- Added score breakdown, matched evidence, missing/weak requirements, keyword coverage, and prioritized recommendations.
- Added explicit caveats that the estimate is not an ATS score or hiring prediction.

### Resume improvement
- Implemented grounded suggestion generation.
- Added original-versus-suggested content editing and accept/reject controls.
- Added prompts and UI warnings that missing metrics and achievements must not be invented.

### Interview flow
- Implemented text interview setup for technical, behavioural/HR, or mixed interviews.
- Added beginner, intermediate, and advanced difficulty choices.
- Added bounded question counts for 3, 5, or 8 questions.
- Implemented role-specific question planning and structured rubrics.
- Implemented session start, answer submission, state persistence, and completion.
- Implemented rubric-based answer evaluation and session reports.
- Added competency breakdowns, strengths, improvement areas, and practice recommendations.

### Provider and prompt safety
- Added a provider interface and Groq adapter behind environment configuration.
- Added bounded structured provider configuration and a safe deterministic fallback.
- Added an abstract avatar provider adapter and Beyond Presence adapter that remains unavailable until configured.
- Added prompt-injection and evidence-grounding policy text.
- Added structured AI output validation utility.

### Interface
- Added landing page, onboarding, dashboard, workspace creation, resume upload/review, analysis, improvement, interview setup, interview room, and report pages.
- Added responsive cards, progress indicators, status errors, navigation, and accessible labels.

### Tests
- Added focused tests for scoring, answer feedback, resume parsing, and unsupported extraction formats.

### Verification status
- Backend unit tests passed: 4 tests passed.
- Frontend production build completed successfully.
- FastAPI health endpoint verified at `http://127.0.0.1:8000/health`.
- Next.js development server returned HTTP 200 at `http://127.0.0.1:3001/`.
- Next.js selected port 3001 because port 3000 was already occupied by another process.

## 2026-12-11 — Local integration fix

- Reproduced the frontend API failure: browser requests from `http://localhost:3001` were blocked by backend CORS, which only allowed port 3000.
- Made allowed production origins configurable with `CORS_ORIGINS`.
- Allowed localhost and 127.0.0.1 development origins on any port, while keeping production origins explicit.
- Updated local setup instructions to use the port printed by Next.js.
- Verified the `localhost:3001` CORS preflight now returns HTTP 200.
- Ran an end-to-end API smoke test: workspace creation, DOCX upload/extraction, analysis, 3-question interview, answer evaluation, and report retrieval all succeeded.
- Confirmed backend health and frontend HTTP responses; backend tests and frontend production build pass after the fix.
