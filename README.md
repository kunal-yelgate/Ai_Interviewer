# AI Interviewer

Evidence-first resume analysis and text interview platform built from the supplied PRD.

## Stack

- Frontend: Next.js, React, TypeScript, Tailwind CSS
- Backend: FastAPI, Pydantic, SQLAlchemy, SQLite for local development
- Resume parsing: PyMuPDF and python-docx
- AI provider adapter: Groq-compatible interface with deterministic fallbacks
- Optional avatar provider: replaceable adapter; disabled until verified

## Run locally

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[test]"
uvicorn app.main:app --reload --port 8000
```

Create `backend/.env` from `.env.example` only if using Groq or changing storage settings.

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

Open the URL printed by Next.js (normally http://localhost:3000). If that port is in use, Next.js chooses another port; development CORS accepts localhost/127.0.0.1 ports. For deployment, set `CORS_ORIGINS` to the exact frontend origins and set `APP_ENV=production`.

## Core flow

1. Enter a name and create a job workspace.
2. Upload a text-based PDF or DOCX resume.
3. Review extracted text and run the evidence-based analysis.
4. Review grounded resume suggestions.
5. Configure and complete a role-specific text interview.
6. Open the AI-generated session report.

## Responsible product behavior

- Match scores are labelled **Job Match Estimate**, not ATS scores.
- Matches require resume excerpts.
- Missing skills are reported as not found, not as proof of absence.
- Resume suggestions cannot supply missing achievements or metrics.
- Interview feedback evaluates answer content only.
- No biometric, emotion, personality, or protected-trait inference is implemented.

## Tests

```powershell
cd backend
pytest
```
