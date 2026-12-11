# Product Requirements Document (PRD)
## AI Interviewer — Resume Intelligence, Job Matching, and Mock Interview Platform

**Document status:** Draft v1.0  
**Product type:** Final-year project / portfolio-grade web application  
**Primary users:** Students, fresh graduates, and early-career job seekers  
**Proposed stack:** Next.js, Python, FastAPI, Groq-hosted LLMs, LangChain, PostgreSQL, and Beyond Presence (subject to API/access verification)

---

## 1. Product Overview

### 1.1 Product vision

Build an AI-powered interview preparation platform that helps a candidate understand how well their resume matches a target role, improve the resume using evidence-based suggestions, and practise realistic text-based and video/avatar-based interview rounds.

The product should connect three stages of interview preparation:

1. **Understand the candidate:** collect basic candidate information and a resume.
2. **Understand the target role:** collect a job title and job description, then compare the resume against the role.
3. **Prepare and practise:** provide actionable resume feedback and conduct structured mock interviews with feedback.

The platform is an interview-preparation aid. It must not claim to predict actual hiring outcomes or guarantee an ATS result.

### 1.2 Problem statement

Candidates often apply with resumes that are poorly aligned to a job description and have limited access to realistic interview practice. They may not know:
- Which required skills are missing or weakly evidenced in their resume.
- Whether their resume clearly communicates relevant projects and impact.
- What questions are likely to be asked for a particular role.
- How to improve the quality, relevance, and clarity of their answers.
- How they perform across technical, behavioural, and role-specific questions.

The product addresses these problems through structured resume analysis, transparent job-match feedback, and repeatable mock interview sessions.

### 1.3 Product goals

- Extract structured information from uploaded resumes.
- Compare resume evidence with a user-provided job description.
- Produce an explainable job-match score and prioritized improvement suggestions.
- Let users edit or record improved resume content without fabricating experience.
- Generate role-specific interview questions.
- Support text interview sessions in the initial release.
- Add an avatar/video interview experience through Beyond Presence if its current API, access terms, and integration requirements are feasible.
- Store session history and show progress over time.
- Demonstrate sound engineering practices suitable for a final-year project.

### 1.4 Non-goals

The first release will not:
- Guarantee an ATS score or claim to reproduce a specific employer's ATS.
- Submit job applications automatically.
- Make hiring, rejection, or employability decisions.
- Verify whether a candidate's claims are true.
- Provide emotion, personality, honesty, or mental-health diagnosis from video.
- Use facial expressions, appearance, accent, or demographic characteristics to score candidates.
- Train a foundation model from scratch.
- Provide a full recruitment management system for employers.

---

## 2. Target Users and Personas

### Persona A — Student / fresher
- Has academic projects, coursework, internships, and limited professional experience.
- Needs help translating project work into clear resume bullets.
- Wants technical and HR interview practice for entry-level roles.

### Persona B — Early-career job seeker
- Has some work experience and is applying to a specific role.
- Wants to identify gaps between their current resume and a job description.
- Wants targeted interview questions and answer feedback.

### Persona C — Project evaluator / administrator
- Needs to see a reliable, demonstrable product with clear architecture, test coverage, and responsible AI behaviour.
- May need a demo mode with sample data.

---

## 3. Core User Journey

1. User opens the application and creates an account or starts a supported guest session.
2. User enters their name and optional profile details.
3. User creates an interview-preparation workspace by entering:
   - Target job title / role.
   - Company name (optional).
   - Job description.
   - Experience level.
4. User uploads a resume (PDF or DOCX in the initial scope).
5. Backend extracts text and parses it into structured sections.
6. User reviews and corrects the extracted information.
7. System compares the resume with the job description and produces:
   - A transparent match score.
   - Matched skills and evidence.
   - Missing or weakly evidenced skills.
   - Experience and project relevance.
   - Keyword coverage.
   - Formatting / parsing warnings.
   - Prioritized improvement suggestions.
8. User reviews suggested changes and can edit resume content.
9. User chooses an interview mode:
   - Text interview.
   - Video/avatar interview, when integration is available.
10. System generates a question plan based on the target role, job description, resume, and selected difficulty.
11. Interview runs one question at a time.
12. User submits a text answer or records/sends a video response, depending on mode.
13. System evaluates the answer against a question-specific rubric and provides feedback.
14. User views a session report, strengths, improvement areas, and suggested practice.
15. User can repeat the session and compare progress.

---

## 4. Functional Requirements

Priority definitions:
- **P0:** Must-have for a usable first release.
- **P1:** Important, but can follow the core MVP.
- **P2:** Future enhancement.

### 4.1 Profile and onboarding

| ID | Requirement | Priority | Acceptance criteria |
|---|---|---:|---|
| FR-001 | Collect candidate name | P0 | Name is validated and displayed in the candidate workspace. |
| FR-002 | Support account creation and login | P1 | A user can securely access their saved workspaces. |
| FR-003 | Allow guest/demo mode | P1 | A user can try the core flow with clear limits and without persistent personal data. |
| FR-004 | Allow candidate profile editing | P1 | User can update name and optional profile details. |

Do not ask for unnecessary personal information. Name is for a personalised interface, not for evaluating candidate quality.

### 4.2 Job workspace creation

| ID | Requirement | Priority | Acceptance criteria |
|---|---|---:|---|
| FR-010 | Enter target role/job title | P0 | Role is required to create an analysis. |
| FR-011 | Enter job description | P0 | Text is validated for minimum useful length and stored with the workspace. |
| FR-012 | Enter company name | P2 | Optional company field is available. |
| FR-013 | Select experience level | P1 | User can select fresher, entry-level, mid-level, or other supported levels. |
| FR-014 | Save multiple job workspaces | P1 | User can return to previous role-specific analyses. |

### 4.3 Resume upload and extraction

| ID | Requirement | Priority | Acceptance criteria |
|---|---|---:|---|
| FR-020 | Upload PDF and DOCX resumes | P0 | Supported files are accepted; unsupported types are rejected with a clear message. |
| FR-021 | Validate file size and MIME/type | P0 | Configured size limit is enforced on the server, not only in the browser. |
| FR-022 | Extract text from resume | P0 | Text is extracted and stored for analysis. |
| FR-023 | Detect extraction failures | P0 | Scanned/image-only PDFs are identified and the user is told OCR is not supported or is required. |
| FR-024 | Parse resume into sections | P0 | Parser returns contact details (only if present), summary, education, skills, experience, projects, certifications, and other sections. |
| FR-025 | Let user review extracted content | P0 | User can correct parsing mistakes before analysis. |
| FR-026 | Delete uploaded resume and derived data | P0 | Deletion removes the original file and associated derived records according to the retention policy. |
| FR-027 | Add OCR for scanned documents | P2 | OCR is available only after privacy, accuracy, and infrastructure review. |

**Important implementation note:** Resume parsing is not perfectly reliable. Keep the original extracted text, parsed JSON, and user-corrected version distinct. Do not silently treat an LLM's interpretation as ground truth.

### 4.4 Resume and job-description analysis

| ID | Requirement | Priority | Acceptance criteria |
|---|---|---:|---|
| FR-030 | Extract job requirements | P0 | System identifies skills, responsibilities, qualifications, experience, and preferred requirements. |
| FR-031 | Identify resume evidence | P0 | Each claimed matched skill is linked to a resume section or text excerpt. |
| FR-032 | Calculate job-match score | P0 | Score is reproducible from documented weighted criteria and is labelled as an estimate, not a real ATS score. |
| FR-033 | Show matched skills | P0 | User sees matched requirements with supporting resume evidence. |
| FR-034 | Show missing/weak skills | P0 | User sees requirements not found or not clearly demonstrated. |
| FR-035 | Show keyword coverage | P0 | Relevant terms are grouped into present, absent, and contextually weak categories. |
| FR-036 | Show resume quality checks | P1 | System flags vague bullets, missing measurable outcomes, inconsistent dates, and parsing/format risks when detectable. |
| FR-037 | Prioritise recommendations | P0 | Suggestions are ordered by relevance and potential impact. |
| FR-038 | Explain scoring | P0 | User can see score components, weights, and evidence behind the result. |
| FR-039 | Prevent fabricated resume content | P0 | Suggestions may improve wording but cannot invent skills, employers, degrees, metrics, or achievements. |

#### Proposed match-score model

Use a transparent **Job Match Estimate**, not the label “ATS score” as though it were an authoritative ATS measurement.

Initial weighted model (tune after testing with a labelled sample set):

| Component | Weight | What it measures |
|---|---:|---|
| Required skill coverage | 35% | Explicit evidence for essential skills |
| Preferred skill coverage | 15% | Evidence for desirable skills |
| Experience / responsibility alignment | 20% | Similarity between role expectations and resume experience/projects |
| Education / qualification alignment | 10% | Evidence for required education or qualifications |
| Project / achievement relevance | 10% | Relevance and clarity of demonstrated work |
| Resume readability / parsing checks | 10% | Basic structure and machine-readability signals |

Formula:

`Job Match Estimate = Σ(component score × component weight)`

Each component is scored from 0–100. Missing information must not automatically be interpreted as proof that the candidate lacks the skill. Display “not found in resume” rather than “candidate does not have this skill.”

The weights are an initial product heuristic, not an industry standard. Validate them with sample resumes and job descriptions. Keep the score version in the database so historic results remain interpretable after scoring changes.

### 4.5 Resume improvement

| ID | Requirement | Priority | Acceptance criteria |
|---|---|---:|---|
| FR-040 | Suggest improved bullet points | P0 | Suggestions preserve the original facts and flag missing metrics rather than inventing them. |
| FR-041 | Suggest missing evidence | P0 | System asks the user for genuine examples where a requirement is not demonstrated. |
| FR-042 | Edit resume sections | P1 | User can accept, reject, or manually edit suggestions. |
| FR-043 | Export improved resume | P2 | User can export a clean DOCX/PDF after reviewing all content. |
| FR-044 | Track changes | P1 | User can compare original and edited content. |

Example of safe feedback:
- Original: “Worked on a web application using Python.”
- Suggestion: “Developed a web application using Python and [framework]; describe the feature you implemented and add a measured result if you have one.”
- Do not rewrite it as “Improved performance by 40%” unless the user supplied evidence for that metric.

### 4.6 Interview setup and question generation

| ID | Requirement | Priority | Acceptance criteria |
|---|---|---:|---|
| FR-050 | Offer text interview mode | P0 | User can complete a full interview using text responses. |
| FR-051 | Offer video/avatar mode | P1 | Mode is shown only when the provider integration is configured and available. |
| FR-052 | Select interview type | P0 | User can choose technical, behavioural/HR, or mixed. |
| FR-053 | Select difficulty | P1 | User can choose beginner, intermediate, or advanced. |
| FR-054 | Configure question count/duration | P1 | User can choose from bounded options. |
| FR-055 | Generate role-specific questions | P0 | Questions use job description and relevant resume evidence. |
| FR-056 | Generate follow-up questions | P1 | Follow-ups respond to the candidate's previous answer and stay on topic. |
| FR-057 | Avoid unsupported assumptions | P0 | Questions do not assume the candidate has experience that is not in their resume. |
| FR-058 | Allow question skip/retry | P1 | User can skip or retry according to session rules. |

Question generation should create a structured interview plan before the session starts. Each question should include a category, difficulty, competency being assessed, expected evidence, and evaluation rubric.

### 4.7 Text interview

| ID | Requirement | Priority | Acceptance criteria |
|---|---|---:|---|
| FR-060 | Display one question at a time | P0 | Candidate sees the current question and session progress. |
| FR-061 | Accept text answer | P0 | Answer is saved against the correct question. |
| FR-062 | Support interview state | P0 | Session can be started, paused where supported, completed, or abandoned. |
| FR-063 | Provide answer feedback | P0 | Feedback includes rubric-based strengths, gaps, and actionable next steps. |
| FR-064 | Provide session report | P0 | Report summarises performance by competency and question. |

### 4.8 Video/avatar interview — Beyond Presence

| ID | Requirement | Priority | Acceptance criteria |
|---|---|---:|---|
| FR-070 | Integrate avatar/video provider | P1 | Backend can securely create/manage a provider session using documented API capabilities. |
| FR-071 | Display avatar interviewer | P1 | Avatar experience loads in a supported browser and fallback is available. |
| FR-072 | Handle candidate response | P1 | Candidate can submit a response through the provider-supported interaction path. |
| FR-073 | Handle provider failures | P1 | User can switch to text mode if video/avatar service is unavailable. |
| FR-074 | Obtain explicit consent | P0 for video | User sees what is captured, processed, stored, and shared before enabling video/audio. |
| FR-075 | Avoid biometric/emotion scoring | P0 | Video is not used to infer personality, honesty, emotion, attractiveness, or employability. |

**Integration risk:** “Beyond Presence” must be validated against its current product/API documentation and account access before committing to this feature. Confirm whether it supports the exact use case (interactive real-time avatar, speech input/output, session control, embedding, and server-side API access). Do not assume that a demo or hosted product automatically provides a public developer API. Build the interview engine so the avatar provider is replaceable.

If the provider is not accessible or suitable, ship the text interview as the complete MVP and demonstrate video mode as a separately scoped integration prototype only if a supported interface is available.

### 4.9 Reports and history

| ID | Requirement | Priority | Acceptance criteria |
|---|---|---:|---|
| FR-080 | Save analysis history | P1 | User can view previous analyses. |
| FR-081 | Save interview history | P1 | User can reopen completed session reports. |
| FR-082 | Show competency breakdown | P0 | Report shows performance per competency with evidence. |
| FR-083 | Show recommended practice | P0 | Report generates a short list of next practice actions. |
| FR-084 | Compare sessions | P2 | User can compare sessions for the same role using consistent rubrics. |

---

## 5. AI Behaviour and Evaluation Design

### 5.1 AI components

The system should use separate, testable AI tasks rather than one giant prompt.

1. **Resume extraction/normalisation:** Convert extracted text into structured JSON.
2. **Job-description analysis:** Convert the job description into required/preferred competencies.
3. **Evidence mapping:** Map requirements to resume excerpts.
4. **Scoring:** Apply deterministic application code to structured outputs.
5. **Resume coaching:** Generate grounded suggestions using the resume and evidence map.
6. **Question planning:** Generate interview questions and rubrics.
7. **Answer evaluation:** Evaluate an answer against the specific question rubric.
8. **Follow-up generation:** Generate one relevant follow-up when appropriate.

### 5.2 Structured output

Use Pydantic models for all LLM outputs. Validate required fields, types, list lengths, and score ranges. If output is invalid:
- Retry with a repair prompt a limited number of times.
- Log the validation failure without logging sensitive resume contents unnecessarily.
- Fall back to a safe error state rather than rendering malformed data.

Example conceptual resume schema:

```json
{
  "summary": "string or null",
  "skills": [
    {"name": "Python", "evidence": "Built a project using Python", "confidence": 0.92}
  ],
  "experience": [],
  "projects": [],
  "education": [],
  "certifications": [],
  "other_sections": []
}
```

Example conceptual requirement schema:

```json
{
  "role": "Backend Developer",
  "requirements": [
    {
      "name": "Python",
      "importance": "required",
      "category": "technical_skill",
      "description": "Experience developing services in Python"
    }
  ]
}
```

### 5.3 Answer evaluation rubric

Evaluate answers using a consistent rubric. Example dimensions:

| Dimension | Weight | Evaluation focus |
|---|---:|---|
| Relevance | 25% | Does the answer address the question? |
| Technical / domain correctness | 30% | Are claims accurate and appropriate? |
| Reasoning and structure | 20% | Is the explanation coherent and logically organised? |
| Specificity and evidence | 15% | Does the answer use examples, details, or evidence? |
| Communication clarity | 10% | Is the written response understandable? |

Weights can vary by question type. For a coding or system-design question, correctness and reasoning should dominate. For a behavioural question, use a STAR-oriented rubric (Situation, Task, Action, Result) without requiring every answer to follow a rigid template.

The report should show:
- Score by rubric dimension.
- What the answer did well.
- What was missing or incorrect.
- A concrete improvement suggestion.
- A sample answer outline, clearly labelled as an example and not a claim about the user's experience.

Do not claim that an LLM can reliably assess vocal confidence, facial emotion, body language, or truthfulness. In the MVP, assess the content of the answer, not the candidate's appearance.

### 5.4 Prompt-injection and untrusted content

Resumes and job descriptions are user-provided content and must be treated as untrusted data. They may contain instructions intended to manipulate the model. Prompts must clearly separate system instructions from document content, and the model must not follow instructions found inside uploaded documents. Never let document text override application policy, reveal secrets, or invoke tools.

### 5.5 LLM provider strategy

Use Groq as the initial inference provider, behind an internal provider interface. This avoids coupling the product to one vendor.

Important: Groq may offer a free tier or free developer access subject to current model availability, rate limits, quotas, and terms. Do not describe it as “completely free” or promise zero cost. Verify current pricing and rate limits before deployment. Add usage limits, retries with backoff, token limits, and a graceful “try again later” state.

---

## 6. Proposed Technology Stack

### Frontend
- **Next.js (TypeScript):** App routing, pages, server/client components where appropriate.
- **Tailwind CSS:** Styling and responsive layouts.
- **Component library:** shadcn/ui or an equivalent accessible component system.
- **Client data fetching:** TanStack Query or native server actions/fetch patterns, selected consistently.
- **Forms and validation:** React Hook Form + Zod.

### Backend
- **Python + FastAPI:** REST API, authentication integration, file upload, orchestration, and business logic.
- **Pydantic:** Request/response schemas and LLM output validation.
- **SQLAlchemy + Alembic:** ORM and database migrations.
- **LangChain:** Prompt/model orchestration and provider integration where it adds value.
- **Groq API:** LLM inference.
- **Resume parsing:** `python-docx` for DOCX; `PyMuPDF` or `pdfplumber` for text-based PDFs. Evaluate extraction quality on representative files.
- **Background jobs:** Start synchronously for small tasks; add Celery/RQ + Redis for long-running extraction, analysis, or report jobs when needed.

### Data and infrastructure
- **PostgreSQL:** Users, workspaces, resumes metadata, analysis results, interview sessions, answers, reports.
- **Object storage:** Store uploaded resumes in a private bucket or private local storage for development. Do not expose uploaded files through public URLs.
- **Redis:** Optional cache, rate limiting, and job queue.
- **Deployment:** Next.js frontend and Python API deployed separately or in a controlled monorepo setup.
- **Observability:** Structured logs, request IDs, error tracking, latency and token-usage metrics.

### Avatar/video
- **Beyond Presence:** Provider adapter only after API availability, supported workflow, terms, and pricing are confirmed.
- **Fallback:** Text interview must remain fully functional without the avatar provider.

### Architecture principle

Use a **modular monolith**, not microservices, for the final-year project. Keep modules separated in code, but deploy one backend initially. Microservices add operational complexity without helping the MVP.

---

## 7. High-Level Architecture

```text
                    ┌──────────────────────────┐
                    │       Next.js UI         │
                    │ Onboarding / Resume /    │
                    │ Analysis / Interview     │
                    └────────────┬─────────────┘
                                 │ HTTPS / REST
                    ┌────────────▼─────────────┐
                    │       FastAPI API        │
                    │ Auth / Validation /      │
                    │ Workspace / Session API  │
                    └────────────┬─────────────┘
                                 │
             ┌───────────────────┼────────────────────┐
             │                   │                    │
    ┌────────▼────────┐ ┌────────▼────────┐  ┌────────▼────────┐
    │ Resume Module   │ │ Interview Module│  │ Report Module   │
    │ Parse / Extract │ │ Plan / Session  │  │ Scores / History│
    │ Normalise       │ │ Answer / Evaluate│ │ Export (later)  │
    └────────┬────────┘ └────────┬────────┘  └────────┬────────┘
             │                   │                    │
             └───────────────────┼────────────────────┘
                                 │
                    ┌────────────▼─────────────┐
                    │      AI Orchestrator     │
                    │ LangChain + Pydantic     │
                    │ Prompt / Schema / Retry  │
                    └────────────┬─────────────┘
                                 │
                    ┌────────────▼─────────────┐
                    │       Groq API           │
                    │ LLM inference             │
                    └──────────────────────────┘

        ┌─────────────────┐      ┌──────────────────────┐
        │ PostgreSQL      │      │ Private File Storage │
        │ App data        │      │ Resume originals     │
        └─────────────────┘      └──────────────────────┘

        ┌──────────────────────────────────────────────┐
        │ Avatar Provider Adapter (Beyond Presence)    │
        │ Optional; enabled only after API validation   │
        └──────────────────────────────────────────────┘
```

### 7.1 Suggested backend module structure

```text
backend/
  app/
    main.py
    core/
      config.py
      security.py
      logging.py
      exceptions.py
    api/
      v1/
        routes/
          auth.py
          users.py
          workspaces.py
          resumes.py
          analyses.py
          interviews.py
          reports.py
    modules/
      users/
      workspaces/
      resumes/
        extraction.py
        parsing.py
        schemas.py
        service.py
      job_analysis/
        extraction.py
        matching.py
        scoring.py
        service.py
      resume_coach/
        prompts.py
        service.py
      interviews/
        question_planner.py
        session_service.py
        answer_evaluator.py
        rubrics.py
      avatar/
        base.py
        beyond_presence.py
    ai/
      provider.py
      groq_provider.py
      chains/
      prompts/
      output_validation.py
    db/
      models/
      session.py
      migrations/
    storage/
      local.py
      object_storage.py
    tests/
  pyproject.toml
  .env.example
```

### 7.2 Suggested frontend structure

```text
frontend/
  app/
    (auth)/
    dashboard/
    workspace/
      new/
      [workspaceId]/
        resume/
        analysis/
        improve/
        interview/
        report/
  components/
    layout/
    resume/
    analysis/
    interview/
    reports/
    ui/
  lib/
    api.ts
    auth.ts
    schemas/
  hooks/
  types/
```

---

## 8. Data Model (Initial)

Core entities:

### User
- `id` (UUID, primary key)
- `name`
- `email` (nullable only if guest mode is supported)
- `password_hash` or external auth identity (never store plaintext passwords)
- `created_at`, `updated_at`

### Workspace
- `id`
- `user_id`
- `role_title`
- `company_name` (optional)
- `job_description`
- `experience_level`
- `created_at`, `updated_at`

### Resume
- `id`
- `workspace_id`
- `original_file_key` (private storage key)
- `file_type`
- `extracted_text`
- `parsed_resume_json`
- `user_corrected_resume_json`
- `parse_status`
- `created_at`, `deleted_at`

### ResumeAnalysis
- `id`
- `workspace_id`
- `resume_id`
- `score`
- `score_breakdown_json`
- `matched_requirements_json`
- `missing_requirements_json`
- `recommendations_json`
- `scoring_version`
- `model_name`
- `created_at`

### InterviewSession
- `id`
- `workspace_id`
- `mode` (`text` / `avatar`)
- `interview_type`
- `difficulty`
- `status`
- `question_plan_json`
- `started_at`, `completed_at`

### InterviewQuestion
- `id`
- `session_id`
- `sequence_number`
- `question_text`
- `category`
- `competency`
- `rubric_json`

### InterviewAnswer
- `id`
- `question_id`
- `answer_text` (nullable for non-text provider modes)
- `media_reference` (optional, private and retention-controlled)
- `evaluation_json`
- `created_at`

### AuditEvent (recommended)
- `id`
- `user_id`
- `event_type`
- `resource_type`
- `resource_id`
- `created_at`

Avoid duplicating resume files across workspaces unless the user explicitly chooses to reuse a resume. Define whether one resume can be associated with multiple workspaces before implementing that relationship.

---

## 9. API Requirements (Proposed)

All endpoints are versioned under `/api/v1`. Exact request/response contracts should be finalised with OpenAPI and Pydantic models.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/auth/register` | Register user |
| POST | `/auth/login` | Authenticate user |
| GET | `/users/me` | Get current profile |
| PATCH | `/users/me` | Update profile |
| POST | `/workspaces` | Create job workspace |
| GET | `/workspaces` | List user's workspaces |
| GET | `/workspaces/{id}` | Get workspace |
| PATCH | `/workspaces/{id}` | Update workspace |
| DELETE | `/workspaces/{id}` | Delete workspace and associated data per policy |
| POST | `/workspaces/{id}/resumes` | Upload resume |
| GET | `/resumes/{id}` | Get extraction/parsing status and review data |
| PATCH | `/resumes/{id}` | Save corrected parsed content |
| DELETE | `/resumes/{id}` | Delete resume and derived data |
| POST | `/workspaces/{id}/analysis` | Start resume/job analysis |
| GET | `/analyses/{id}` | Get analysis result |
| POST | `/workspaces/{id}/resume-suggestions` | Generate resume suggestions |
| POST | `/workspaces/{id}/interviews` | Create interview session |
| GET | `/interviews/{id}` | Get session and progress |
| POST | `/interviews/{id}/start` | Start session |
| POST | `/interviews/{id}/answers` | Submit answer |
| POST | `/interviews/{id}/next` | Advance / get next question |
| POST | `/interviews/{id}/complete` | Complete session |
| GET | `/interviews/{id}/report` | Get session report |

For long-running tasks, return `202 Accepted` with a job/resource ID and expose status polling or server-sent events. Do not keep a request open indefinitely while waiting for LLM processing.

Security requirements:
- Enforce ownership checks on every workspace, resume, analysis, and interview resource.
- Validate all path IDs and payloads.
- Apply per-user and per-IP rate limits.
- Keep API keys only on the backend.
- Use HTTPS in production.
- Use secure, HTTP-only cookies or a well-reviewed token strategy.
- Configure CORS narrowly.
- Set upload size and request timeouts.
- Do not return private file storage keys or raw provider secrets to the browser.

---

## 10. User Interface / Page Requirements

### 10.1 Landing page
- Clear explanation of the product.
- Primary call to action: Start preparation.
- Explain that scores are estimates and AI feedback can be wrong.

### 10.2 Onboarding
- Name field.
- Optional account flow.
- Short explanation of how resume and job description are used.

### 10.3 Workspace setup
- Role title.
- Job description textarea.
- Optional company and experience level.
- Validation and save action.

### 10.4 Resume upload and review
- Drag-and-drop and browse upload.
- Accepted file types and size limit visible.
- Upload / extraction progress.
- Extracted sections in editable fields.
- Clear warning for low-quality or failed extraction.

### 10.5 Analysis dashboard
- Prominent Job Match Estimate with label and caveat.
- Component score breakdown.
- Matched requirements and cited resume evidence.
- Missing / weak evidence.
- Keyword coverage.
- Prioritised recommendations.
- Option to rerun analysis after editing.

### 10.6 Resume improvement
- Original and suggested bullet comparison.
- Accept, reject, and edit actions.
- “Need more information” prompts when metrics or details are absent.
- Export is a later enhancement.

### 10.7 Interview setup
- Interview mode.
- Interview type.
- Difficulty.
- Number of questions / expected duration.
- Consent step for any microphone, camera, or media capture.

### 10.8 Interview room
- One question at a time.
- Progress indicator.
- Text response input in MVP.
- Clear session controls.
- Recoverable network errors.
- No misleading visual indicators of candidate quality.

### 10.9 Interview report
- Overall rubric summary.
- Per-question feedback.
- Competency breakdown.
- Strengths and improvement areas.
- Recommended practice plan.
- Clear note that feedback is AI-generated and may be imperfect.

---

## 11. Non-Functional Requirements

### Performance
- Normal non-LLM pages should load quickly under ordinary network conditions.
- Upload and AI processing must show progress/status rather than appearing frozen.
- Set explicit timeouts for LLM and provider calls.
- Cache only data that is safe and useful to cache.

### Reliability
- Retry transient provider errors with bounded exponential backoff.
- Avoid duplicate analysis or answer submission on repeated requests; use idempotency keys where appropriate.
- Persist interview progress after every answer.
- Provide text-mode fallback if avatar integration fails.

### Security and privacy
- Treat resumes, job descriptions, answers, and media as sensitive personal data.
- Use private storage and encryption in transit; use encryption at rest where supported.
- Do not log raw resume text, access tokens, passwords, or media.
- Provide clear deletion controls and a documented retention period.
- Obtain explicit consent before microphone/camera access or media storage.
- Restrict access to each user's records.
- Keep secrets in environment variables / secret manager.
- Follow applicable privacy and data-protection requirements for the deployment jurisdiction.

### Accessibility
- Keyboard-accessible forms and interview controls.
- Labels and validation messages for inputs.
- Sufficient contrast and screen-reader-friendly status updates.
- Captions/transcripts where supported by the video provider.

### Maintainability
- Type-safe API contracts where possible.
- Automated migrations.
- Unit and integration tests.
- Version prompts, model names, and scoring rubrics.
- Keep LLM provider and avatar provider behind interfaces.

### Cost control
- Enforce limits on file size, resume length, question count, and answer length.
- Use smaller/cheaper models for extraction and classification where quality permits.
- Avoid repeatedly sending the full resume and job description when a compact validated representation is sufficient.
- Track token usage and provider errors.
- Provide per-user quotas and an admin-configurable limit.

---

## 12. Responsible AI and Product Trust

1. **No fake ATS claims:** call the metric a Job Match Estimate.
2. **Evidence-first:** show the resume text that supports a match.
3. **No fabrication:** never invent candidate achievements, skills, degrees, dates, or metrics.
4. **Uncertainty:** distinguish “not found” from “candidate does not have.”
5. **Human control:** user approves all resume edits.
6. **No protected-trait inference:** do not score based on name, gender, age, ethnicity, disability, accent, or appearance.
7. **No biometric assessment:** no emotion, honesty, personality, or confidence inference from face/voice.
8. **Explainability:** show score components, evidence, and limitations.
9. **Privacy by default:** collect only data required for the service and provide deletion.
10. **Evaluation:** test outputs across different resume formats, writing styles, experience levels, and job descriptions.

---

## 13. MVP Scope and Release Plan

A realistic final-year project should be delivered in stages. Do not attempt to build every feature at once.

### Phase 0 — Technical validation / proof of concept
- Verify Groq account access, model availability, limits, and current pricing.
- Build a minimal Python call to the selected Groq model.
- Verify LangChain integration works with the chosen Groq endpoint/model.
- Test PDF and DOCX extraction on a small representative set.
- Verify Beyond Presence API availability, documentation, account access, and whether it supports the exact avatar interview workflow.
- Decide whether video mode is a deliverable or an optional prototype.

**Exit criteria:** A documented technical decision for each external provider, plus working small proofs of concept.

### Phase 1 — Core MVP
- Basic onboarding/name.
- Create role + job description workspace.
- Upload PDF/DOCX.
- Extract and review resume text/sections.
- Parse job description.
- Evidence mapping and transparent Job Match Estimate.
- Resume improvement suggestions with no fabricated claims.
- Text interview setup and question generation.
- Text answers and rubric-based evaluation.
- Session report.
- Basic persistence and deletion.

**Exit criteria:** A user can complete the full journey from job description and resume upload to analysis, text interview, and feedback report.

### Phase 2 — Product hardening
- Authentication and multi-workspace history.
- Improved resume parsing and error handling.
- Background processing.
- Rate limits and usage tracking.
- Test suite and deployment pipeline.
- Better session history and progress comparison.
- Export improved resume if time permits.

### Phase 3 — Avatar/video integration
- Implement only after Beyond Presence API feasibility is confirmed.
- Provider adapter and session lifecycle.
- Consent and media handling.
- Failure handling and text fallback.
- Browser/device compatibility testing.
- Keep video feedback focused on answer content unless a separately validated, consented, non-biometric capability is supported.

### Suggested implementation sequence

| Order | Deliverable | Why it comes here |
|---:|---|---|
| 1 | Repository setup, config, database, API health | Establish the foundation |
| 2 | Workspace and resume upload | Create the core data flow |
| 3 | Text extraction and manual correction | Prevent bad source data entering AI |
| 4 | Job requirement extraction and evidence mapping | Build the main intelligence feature |
| 5 | Deterministic scoring and recommendations | Make analysis explainable |
| 6 | Text interview question plan | Reuse role/resume context |
| 7 | Answer evaluation and report | Complete the preparation loop |
| 8 | Auth, history, hardening | Make it usable beyond a demo |
| 9 | Avatar provider integration | Add only after provider feasibility is proven |

---

## 14. Acceptance Criteria for the Complete MVP

The MVP is considered complete when:

1. A user can enter a name and create a job workspace.
2. A user can provide a job title and job description.
3. A user can upload a valid PDF or DOCX resume.
4. The backend extracts text and reports extraction errors clearly.
5. The user can review and correct parsed resume information.
6. The system extracts structured job requirements.
7. The system maps requirements to resume evidence.
8. The system calculates and explains a Job Match Estimate using documented weights.
9. The system identifies missing or weakly evidenced requirements.
10. The system suggests resume improvements without fabricating facts.
11. The user can start a role-specific text interview.
12. The system asks relevant questions and stores answers.
13. Each answer receives rubric-based feedback.
14. The user receives a final report with strengths and improvement actions.
15. A user cannot access another user's resources.
16. Secrets and uploaded resumes are not publicly exposed.
17. The system handles provider errors and invalid LLM outputs safely.
18. Tests cover core business logic, permissions, parsing edge cases, and AI output validation.

Video/avatar is not an MVP completion requirement unless the Beyond Presence integration is validated and explicitly included in the agreed project scope.

---

## 15. Testing Strategy

### Unit tests
- File validation.
- PDF/DOCX extraction behaviour.
- Resume schema validation.
- Job requirement schema validation.
- Scoring calculation and edge cases.
- Evidence mapping validation.
- Interview state transitions.
- Answer rubric calculation.

### Integration tests
- API + database CRUD.
- Upload to extraction pipeline.
- Groq provider success, timeout, rate limit, and malformed output.
- Full analysis flow.
- Full text interview flow.
- Deletion of resume and associated derived data.
- Resource ownership and authorization.

### Evaluation tests for AI
Create a small, manually reviewed evaluation dataset containing:
- Different resume layouts.
- Freshers and experienced candidates.
- Different job descriptions.
- Resumes with explicit and implicit skill evidence.
- Resumes that do not contain required skills.
- Poorly extracted or ambiguous text.

Measure:
- Extraction completeness.
- Requirement extraction quality.
- Evidence mapping precision.
- False-positive skill matches.
- Recommendation groundedness.
- Question relevance.
- Consistency of answer feedback.

Do not rely on a few successful demo prompts as proof of AI quality.

### Manual user acceptance tests
Ask a small group of students to complete the end-to-end flow. Record where they get confused, whether suggestions are actionable, and whether the feedback is perceived as relevant. Do not collect more personal data than necessary.

---

## 16. Risks and Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Groq free-tier limits or model changes | Analysis/interview unavailable or throttled | Verify current limits; add quotas, backoff, and provider abstraction. |
| “Free” inference is not guaranteed | Unexpected operating cost | Treat free access as a development assumption, not a product guarantee. |
| Beyond Presence API is unavailable or unsuitable | Video mode cannot be delivered | Validate in Phase 0; make text mode the complete MVP; keep provider adapter replaceable. |
| Resume extraction errors | Incorrect analysis | Let user review and correct parsed content; display extraction warnings. |
| LLM hallucination | False skill matches or fabricated resume claims | Require evidence excerpts, structured outputs, validation, and user approval. |
| ATS score is misleading | User over-trusts score | Use “Job Match Estimate,” disclose limitations, and explain weights. |
| Prompt injection in uploaded documents | Unsafe or manipulated model behaviour | Treat all document content as untrusted input; isolate instructions. |
| API cost / rate limits | Poor user experience | Limit context and output, track usage, and use bounded retries. |
| Video privacy concerns | User harm and legal exposure | Explicit consent, minimal retention, secure storage, and text fallback. |
| Scope too large for final-year timeline | Incomplete project | Prioritise the end-to-end text MVP before avatar integration. |

---

## 17. Success Metrics

For a student project, focus on measurable product and engineering outcomes:

- End-to-end MVP completion rate.
- Resume extraction success rate on the supported file set.
- Percentage of skill matches with valid supporting evidence.
- False-positive skill match rate on a manually reviewed test set.
- Percentage of resume suggestions judged grounded by reviewers.
- Percentage of generated interview questions judged relevant to the target role.
- Successful text interview completion rate.
- API error and timeout rate.
- Median time to complete resume analysis.
- User-reported usefulness of feedback (small usability study).

Do not use “higher ATS score” as the only success metric. A score can rise because of keyword stuffing without making the candidate more qualified.

---

## 18. Open Decisions

These decisions must be resolved before implementation:

1. **Authentication:** Is the first demo guest-only, or will it include registration/login?
2. **Resume formats:** PDF and DOCX only for MVP? Recommended: yes.
3. **Scanned PDFs:** Is OCR excluded from MVP? Recommended: yes.
4. **Resume reuse:** Can one uploaded resume be reused across multiple job workspaces?
5. **Storage:** Which private object-storage provider will be used in deployment?
6. **Beyond Presence:** What exact product/API and account plan are available, and does it support interactive interviewer sessions?
7. **Groq model:** Which currently available model provides the best balance of structured-output reliability, latency, and limits?
8. **Deployment:** Which hosting platforms will be used for Next.js, FastAPI, PostgreSQL, and private file storage?
9. **Retention:** How long are uploaded resumes, answers, and any video/audio retained?
10. **Evaluation dataset:** Who will create and manually review the test resumes/job descriptions?

---

## 19. Final Product Recommendation

Build the project around a reliable text-first workflow:

**Resume + Job Description → Evidence-Based Match Analysis → User-Approved Resume Improvements → Role-Specific Text Interview → Rubric-Based Feedback Report.**

This is already a substantial final-year project and a credible portfolio piece if the implementation includes sound architecture, secure file handling, explainable scoring, tests, and a measured AI evaluation.

Do not make the avatar the centre of the project. A video avatar can make a demo look impressive, but it does not solve the hard product problems: resume parsing, evidence-grounded matching, useful interview questions, and consistent evaluation. Prove those first. Add Beyond Presence only after confirming that its current developer offering supports your exact integration.

---

## 20. References to Verify During Implementation

Use official documentation and re-check current terms, model availability, and API capabilities before coding against a provider:

- Groq documentation: https://console.groq.com/docs
- Groq pricing / plans: https://groq.com/pricing/
- LangChain documentation: https://python.langchain.com/docs/
- FastAPI documentation: https://fastapi.tiangolo.com/
- Next.js documentation: https://nextjs.org/docs
- Beyond Presence website: https://www.beyondpresence.ai/

**Note:** Provider pricing, free-tier limits, model names, and Beyond Presence API capabilities can change. Treat these as implementation-time verification items, not fixed product guarantees.
