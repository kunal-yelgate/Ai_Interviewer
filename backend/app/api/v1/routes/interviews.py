import json
from datetime import datetime

from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session

from app.api.v1.routes.workspaces import owned_workspace
from app.core.exceptions import not_found
from app.core.security import resolve_user_id
from app.db.models import InterviewAnswer, InterviewQuestion, InterviewSession, Resume
from app.db.session import get_db
from app.modules.interviews.answer_evaluator import evaluate_answer
from app.modules.interviews.question_planner import build_question_plan
from app.modules.interviews.schemas import AnswerCreate, InterviewCreate
from app.modules.interviews.session_service import get_current_question

router = APIRouter(prefix="/interviews", tags=["interviews"])


def owned_session(db: Session, session_id: str, user_id: str) -> InterviewSession:
    session = db.get(InterviewSession, session_id)
    if not session:
        raise not_found("Interview session")
    owned_workspace(db, session.workspace_id, user_id)
    return session


def serialize_question(question: InterviewQuestion) -> dict:
    return {
        "id": question.id,
        "sequence_number": question.sequence_number,
        "question_text": question.question_text,
        "category": question.category,
        "competency": question.competency,
        "rubric": json.loads(question.rubric_json),
    }


@router.post("/workspaces/{workspace_id}/interviews", status_code=201)
def create_interview(workspace_id: str, payload: InterviewCreate, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    workspace = owned_workspace(db, workspace_id, user_id)
    if payload.mode == "avatar":
        raise HTTPException(400, "Avatar mode is unavailable. Text mode is fully supported.")
    resume = db.query(Resume).filter(Resume.workspace_id == workspace_id).order_by(Resume.created_at.desc()).first()
    resume_text = resume.extracted_text if resume else ""
    plan = build_question_plan(workspace.role_title, workspace.job_description, resume_text, payload.interview_type, payload.difficulty, payload.question_count)
    session = InterviewSession(
        workspace_id=workspace_id,
        mode="text",
        interview_type=payload.interview_type,
        difficulty=payload.difficulty,
        status="created",
        question_plan_json=json.dumps(plan),
    )
    db.add(session)
    db.flush()
    for index, item in enumerate(plan, start=1):
        db.add(InterviewQuestion(
            session_id=session.id,
            sequence_number=index,
            question_text=item["question_text"],
            category=item["category"],
            competency=item["competency"],
            rubric_json=json.dumps(item["rubric"]),
        ))
    db.commit()
    db.refresh(session)
    return serialize_session(session, db)


def serialize_session(session: InterviewSession, db: Session) -> dict:
    questions = db.query(InterviewQuestion).filter(InterviewQuestion.session_id == session.id).order_by(InterviewQuestion.sequence_number).all()
    answered = db.query(InterviewAnswer).join(InterviewQuestion).filter(InterviewQuestion.session_id == session.id).all()
    current = get_current_question(session, db)
    return {
        "id": session.id,
        "workspace_id": session.workspace_id,
        "mode": session.mode,
        "interview_type": session.interview_type,
        "difficulty": session.difficulty,
        "status": session.status,
        "question_count": len(questions),
        "answered_count": len(answered),
        "current_question": serialize_question(current) if current else None,
        "started_at": session.started_at,
        "completed_at": session.completed_at,
    }


@router.get("/{session_id}")
def get_session(session_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    session = owned_session(db, session_id, resolve_user_id(authorization, x_guest_id))
    return serialize_session(session, db)


@router.post("/{session_id}/start")
def start_session(session_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    session = owned_session(db, session_id, resolve_user_id(authorization, x_guest_id))
    if session.status == "created":
        session.status = "in_progress"
        session.started_at = datetime.utcnow()
        db.commit()
    return serialize_session(session, db)


@router.post("/{session_id}/answers")
def submit_answer(session_id: str, payload: AnswerCreate, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    session = owned_session(db, session_id, resolve_user_id(authorization, x_guest_id))
    question = db.get(InterviewQuestion, payload.question_id)
    if not question or question.session_id != session.id:
        raise not_found("Question")
    existing = db.query(InterviewAnswer).filter(InterviewAnswer.question_id == question.id).first()
    if existing:
        raise HTTPException(409, "This question has already been answered")
    evaluation = evaluate_answer(payload.answer_text, json.loads(question.rubric_json))
    answer = InterviewAnswer(question_id=question.id, answer_text=payload.answer_text, evaluation_json=json.dumps(evaluation))
    db.add(answer)
    if session.status == "created":
        session.status = "in_progress"
        session.started_at = datetime.utcnow()
    db.commit()
    db.refresh(answer)
    return {"evaluation": evaluation, "answer_id": answer.id}


@router.post("/{session_id}/next")
def next_question(session_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    session = owned_session(db, session_id, resolve_user_id(authorization, x_guest_id))
    current = get_current_question(session, db)
    if current:
        return {"current_question": serialize_question(current), "completed": False}
    return {"current_question": None, "completed": True}


@router.post("/{session_id}/complete")
def complete_session(session_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    session = owned_session(db, session_id, resolve_user_id(authorization, x_guest_id))
    if session.status != "in_progress" and session.status != "completed":
        raise HTTPException(409, "Session cannot be completed from its current state")
    session.status = "completed"
    session.completed_at = datetime.utcnow()
    db.commit()
    return serialize_session(session, db)
