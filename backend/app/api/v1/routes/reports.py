import json
from datetime import datetime

from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session

from app.api.v1.routes.interviews import owned_session
from app.core.security import resolve_user_id
from app.db.models import InterviewAnswer, InterviewQuestion
from app.db.session import get_db

router = APIRouter(tags=["reports"])


@router.get("/interviews/{session_id}/report")
def interview_report(session_id: str, authorization: str | None = Header(default=None), x_guest_id: str | None = Header(default=None, alias="X-Guest-ID"), db: Session = Depends(get_db)):
    session = owned_session(db, session_id, resolve_user_id(authorization, x_guest_id))
    questions = db.query(InterviewQuestion).filter(InterviewQuestion.session_id == session_id).order_by(InterviewQuestion.sequence_number).all()
    per_question = []
    competency_totals: dict[str, list[int]] = {}
    for question in questions:
        answer = db.query(InterviewAnswer).filter(InterviewAnswer.question_id == question.id).first()
        evaluation = json.loads(answer.evaluation_json) if answer else None
        per_question.append({
            "sequence_number": question.sequence_number,
            "question": question.question_text,
            "category": question.category,
            "competency": question.competency,
            "answer": answer.answer_text if answer else None,
            "evaluation": evaluation,
        })
        if evaluation:
            competency_totals.setdefault(question.competency, []).append(evaluation["overall_score"])

    competency_breakdown = [
        {"competency": name, "score": round(sum(scores) / len(scores)), "questions": len(scores)}
        for name, scores in competency_totals.items()
    ]
    all_scores = [item["evaluation"]["overall_score"] for item in per_question if item["evaluation"]]
    overall = round(sum(all_scores) / len(all_scores)) if all_scores else 0
    strengths = []
    gaps = []
    for item in per_question:
        if item["evaluation"]:
            strengths.extend(item["evaluation"]["strengths"])
            gaps.extend(item["evaluation"]["gaps"])
    practice = [
        "Prepare two role-relevant STAR examples with honest outcomes.",
        "Practice explaining technical decisions and tradeoffs in 60–90 seconds.",
        "For weak skills, use the resume analysis to add genuine evidence rather than keywords.",
    ]
    return {
        "session_id": session.id,
        "status": session.status,
        "overall_score": overall,
        "competency_breakdown": competency_breakdown,
        "per_question": per_question,
        "strengths": list(dict.fromkeys(strengths)),
        "improvement_areas": list(dict.fromkeys(gaps)),
        "recommended_practice": practice,
        "caveat": "AI-generated feedback may be imperfect. It evaluates answer content, not appearance or personality.",
        "generated_at": datetime.utcnow().isoformat(),
    }
