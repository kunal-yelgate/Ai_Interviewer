from pydantic import BaseModel, Field


class InterviewCreate(BaseModel):
    mode: str = Field(default="text", pattern="^(text|avatar)$")
    interview_type: str = Field(default="mixed", pattern="^(technical|behavioural|mixed)$")
    difficulty: str = Field(default="intermediate", pattern="^(beginner|intermediate|advanced)$")
    question_count: int = Field(default=5, ge=3, le=10)


class AnswerCreate(BaseModel):
    question_id: str
    answer_text: str = Field(min_length=1, max_length=5000)
