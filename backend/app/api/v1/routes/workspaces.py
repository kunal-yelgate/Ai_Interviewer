from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session

from app.core.exceptions import not_found
from app.core.security import resolve_user_id
import json

from app.db.models import InterviewQuestion, InterviewSession, Resume, Workspace
from app.db.session import get_db
from app.modules.workspaces.schemas import WorkspaceCreate, WorkspaceResponse, WorkspaceUpdate
from app.modules.interviews.schemas import InterviewCreate
from app.modules.interviews.question_planner import build_question_plan

router = APIRouter(prefix="/workspaces", tags=["workspaces"])


def owned_workspace(db: Session, workspace_id: str, user_id: str) -> Workspace:
    workspace = db.query(Workspace).filter(Workspace.id == workspace_id, Workspace.user_id == user_id).first()
    if not workspace:
        raise not_found("Workspace")
    return workspace


@router.post("", response_model=WorkspaceResponse)
def create_workspace(payload: WorkspaceCreate, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    workspace = Workspace(user_id=user_id, **payload.model_dump())
    db.add(workspace)
    db.commit()
    db.refresh(workspace)
    return workspace


@router.get("", response_model=list[WorkspaceResponse])
def list_workspaces(authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    return db.query(Workspace).filter(Workspace.user_id == user_id).order_by(Workspace.updated_at.desc()).all()


@router.get("/{workspace_id}", response_model=WorkspaceResponse)
def get_workspace(workspace_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    return owned_workspace(db, workspace_id, resolve_user_id(authorization, x_guest_id))


@router.patch("/{workspace_id}", response_model=WorkspaceResponse)
def update_workspace(workspace_id: str, payload: WorkspaceUpdate, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    workspace = owned_workspace(db, workspace_id, resolve_user_id(authorization, x_guest_id))
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(workspace, key, value)
    db.commit()
    db.refresh(workspace)
    return workspace


@router.delete("/{workspace_id}")
def delete_workspace(workspace_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    workspace = owned_workspace(db, workspace_id, resolve_user_id(authorization, x_guest_id))
    for resume in workspace.resumes:
        try:
            from pathlib import Path
            Path(resume.original_file_key).unlink(missing_ok=True)
        except OSError:
            pass
    db.delete(workspace)
    db.commit()
    return {"deleted": True}


@router.post("/{workspace_id}/interviews", status_code=201)
def create_workspace_interview(workspace_id: str, payload: InterviewCreate, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    from fastapi import HTTPException

    user_id = resolve_user_id(authorization, x_guest_id)
    workspace = owned_workspace(db, workspace_id, user_id)
    if payload.mode == "avatar":
        raise HTTPException(400, "Avatar mode is unavailable. Text mode is fully supported.")
    resume = db.query(Resume).filter(Resume.workspace_id == workspace_id).order_by(Resume.created_at.desc()).first()
    plan = build_question_plan(workspace.role_title, workspace.job_description, resume.extracted_text if resume else "", payload.interview_type, payload.difficulty, payload.question_count)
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
    return {"id": session.id}
