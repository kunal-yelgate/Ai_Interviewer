import json

from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session

from app.api.v1.routes.workspaces import owned_workspace
from app.core.exceptions import not_found
from app.core.security import resolve_user_id
from app.db.models import Resume, ResumeAnalysis
from app.db.session import get_db
from app.modules.job_analysis.service import analyze

router = APIRouter(tags=["analyses"])


@router.post("/workspaces/{workspace_id}/analysis")
def run_analysis(workspace_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    workspace = owned_workspace(db, workspace_id, user_id)
    resume = db.query(Resume).filter(Resume.workspace_id == workspace_id, Resume.deleted_at.is_(None)).order_by(Resume.created_at.desc()).first()
    if not resume:
        raise not_found("Resume")
    parsed = json.loads(resume.user_corrected_resume_json or resume.parsed_resume_json or "{}")
    result = analyze(workspace.role_title, workspace.job_description, resume.extracted_text, parsed)
    analysis = ResumeAnalysis(
        workspace_id=workspace_id,
        resume_id=resume.id,
        score=result["score"],
        score_breakdown_json=json.dumps(result["score_breakdown"]),
        matched_requirements_json=json.dumps(result["matched_requirements"]),
        missing_requirements_json=json.dumps(result["missing_requirements"]),
        recommendations_json=json.dumps(result["recommendations"]),
        scoring_version=result["scoring_version"],
        model_name=result["model_name"],
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)
    return analysis_response(analysis)


def analysis_response(analysis: ResumeAnalysis) -> dict:
    return {
        "id": analysis.id,
        "workspace_id": analysis.workspace_id,
        "resume_id": analysis.resume_id,
        "score": round(analysis.score),
        "score_breakdown": json.loads(analysis.score_breakdown_json),
        "matched_requirements": json.loads(analysis.matched_requirements_json),
        "missing_requirements": json.loads(analysis.missing_requirements_json),
        "keyword_coverage": {
            "present": [item["name"] for item in json.loads(analysis.matched_requirements_json)],
            "absent": [item["name"] for item in json.loads(analysis.missing_requirements_json)],
            "weak": [],
        },
        "recommendations": json.loads(analysis.recommendations_json),
        "scoring_version": analysis.scoring_version,
        "model_name": analysis.model_name,
        "created_at": analysis.created_at,
    }


@router.get("/analyses/{analysis_id}")
def get_analysis(analysis_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    analysis = db.get(ResumeAnalysis, analysis_id)
    if not analysis:
        raise not_found("Analysis")
    owned_workspace(db, analysis.workspace_id, user_id)
    return analysis_response(analysis)


@router.post("/workspaces/{workspace_id}/resume-suggestions")
def resume_suggestions(workspace_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    user_id = resolve_user_id(authorization, x_guest_id)
    workspace = owned_workspace(db, workspace_id, user_id)
    resume = db.query(Resume).filter(Resume.workspace_id == workspace_id).order_by(Resume.created_at.desc()).first()
    if not resume:
        raise not_found("Resume")
    text = resume.extracted_text
    suggestions = []
    lines = [line.strip() for line in text.splitlines() if len(line.strip()) > 30][:8]
    for line in lines:
        suggestions.append({
            "original": line,
            "suggestion": f"{line.rstrip('.')} — clarify the feature you implemented and add a measured result if you have one.",
            "needs_more_information": True,
            "accepted": False,
        })
    if not suggestions:
        suggestions.append({
            "original": "Your extracted resume text was sparse.",
            "suggestion": "Review and add a real project or work experience bullet that describes your action and any honest result.",
            "needs_more_information": True,
            "accepted": False,
        })
    return {"suggestions": suggestions, "note": "Suggestions preserve source facts and never supply missing metrics or achievements."}
