from datetime import datetime
import json

from app.db.models import InterviewAnswer, InterviewQuestion, InterviewSession


def get_current_question(session: InterviewSession, db) -> InterviewQuestion | None:
    questions = db.query(InterviewQuestion).filter(InterviewQuestion.session_id == session.id).order_by(InterviewQuestion.sequence_number).all()
    answered_ids = {answer.question_id for answer in db.query(InterviewAnswer).join(InterviewQuestion).filter(InterviewQuestion.session_id == session.id).all()}
    for question in questions:
        if question.id not in answered_ids:
            return question
    return None
