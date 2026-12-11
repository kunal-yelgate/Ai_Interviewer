import json
import uuid
from pathlib import Path

from fastapi import APIRouter, Depends, Header, HTTPException, UploadFile, File
from sqlalchemy.orm import Session

from app.api.v1.routes.workspaces import owned_workspace
from app.core.config import settings
from app.core.exceptions import not_found
from app.core.security import resolve_user_id
from app.db.models import Resume
from app.db.session import get_db
from app.modules.resumes.extraction import extract_text
from app.modules.resumes.parsing import parse_resume
from app.modules.resumes.schemas import ResumeResponse

router = APIRouter(tags=["resumes"])

ALLOWED_TYPES = {
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
}


@router.post("/workspaces/{workspace_id}/resumes")
async def upload_resume(workspace_id: str, file: UploadFile = File(...), authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    owned_workspace(db, workspace_id, user_id)
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(400, "Only PDF and DOCX resumes are supported")
    content = await file.read(settings.max_upload_bytes + 1)
    if len(content) > settings.max_upload_bytes:
        raise HTTPException(413, f"Resume exceeds the {settings.max_upload_mb} MB limit")
    suffix = ".pdf" if file.content_type == "application/pdf" else ".docx"
    file_key = settings.storage_path / f"{uuid.uuid4()}{suffix}"
    file_key.write_bytes(content)

    resume = Resume(
        workspace_id=workspace_id,
        original_file_key=str(file_key),
        file_type=file.content_type,
        parse_status="processing",
    )
    db.add(resume)
    db.commit()
    db.refresh(resume)
    try:
        text, status_name = extract_text(str(file_key), file.content_type)
        resume.extracted_text = text
        resume.parsed_resume_json = json.dumps(parse_resume(text))
        resume.user_corrected_resume_json = resume.parsed_resume_json
        resume.parse_status = status_name
    except Exception as exc:
        resume.parse_status = "failed"
        resume.extracted_text = ""
        resume.parsed_resume_json = "{}"
        resume.user_corrected_resume_json = "{}"
    db.commit()
    db.refresh(resume)
    return resume_response(resume)


def resume_response(resume: Resume) -> dict:
    return {
        "id": resume.id,
        "workspace_id": resume.workspace_id,
        "file_type": resume.file_type,
        "extracted_text": resume.extracted_text,
        "parsed_resume_json": json.loads(resume.parsed_resume_json or "{}"),
        "user_corrected_resume_json": json.loads(resume.user_corrected_resume_json or "{}"),
        "parse_status": resume.parse_status,
        "created_at": resume.created_at,
    }


@router.get("/resumes/{resume_id}")
def get_resume(resume_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    resume = db.get(Resume, resume_id)
    if not resume:
        raise not_found("Resume")
    owned_workspace(db, resume.workspace_id, user_id)
    return resume_response(resume)


@router.patch("/resumes/{resume_id}")
def update_resume(resume_id: str, payload: dict, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    resume = db.get(Resume, resume_id)
    if not resume:
        raise not_found("Resume")
    owned_workspace(db, resume.workspace_id, user_id)
    corrected = payload.get("user_corrected_resume_json")
    if not isinstance(corrected, dict):
        raise HTTPException(400, "user_corrected_resume_json must be an object")
    resume.user_corrected_resume_json = json.dumps(corrected)
    resume.parse_status = "completed"
    db.commit()
    db.refresh(resume)
    return resume_response(resume)


@router.delete("/resumes/{resume_id}")
def delete_resume(resume_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    resume = db.get(Resume, resume_id)
    if not resume:
        raise not_found("Resume")
    owned_workspace(db, resume.workspace_id, user_id)
    Path(resume.original_file_key).unlink(missing_ok=True)
    db.delete(resume)
    db.commit()
    return {"deleted": True}
