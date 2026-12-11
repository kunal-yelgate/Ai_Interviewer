import uuid
from datetime import datetime
from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


def uid() -> str:
    return str(uuid.uuid4())


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    name: Mapped[str] = mapped_column(String, default="Candidate")
    email: Mapped[str | None] = mapped_column(String, unique=True, nullable=True)
    password_hash: Mapped[str | None] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())
    workspaces: Mapped[list["Workspace"]] = relationship(back_populates="user", cascade="all, delete-orphan")


class Workspace(Base):
    __tablename__ = "workspaces"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    user_id: Mapped[str] = mapped_column(String, ForeignKey("users.id"), index=True)
    role_title: Mapped[str] = mapped_column(String)
    company_name: Mapped[str] = mapped_column(String, default="")
    job_description: Mapped[str] = mapped_column(Text)
    experience_level: Mapped[str] = mapped_column(String, default="entry-level")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())
    user: Mapped[User] = relationship(back_populates="workspaces")
    resumes: Mapped[list["Resume"]] = relationship(back_populates="workspace", cascade="all, delete-orphan")
    analyses: Mapped[list["ResumeAnalysis"]] = relationship(back_populates="workspace", cascade="all, delete-orphan")
    sessions: Mapped[list["InterviewSession"]] = relationship(back_populates="workspace", cascade="all, delete-orphan")


class Resume(Base):
    __tablename__ = "resumes"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    workspace_id: Mapped[str] = mapped_column(String, ForeignKey("workspaces.id"), index=True)
    original_file_key: Mapped[str] = mapped_column(String)
    file_type: Mapped[str] = mapped_column(String)
    extracted_text: Mapped[str] = mapped_column(Text, default="")
    parsed_resume_json: Mapped[str] = mapped_column(Text, default="{}")
    user_corrected_resume_json: Mapped[str] = mapped_column(Text, default="{}")
    parse_status: Mapped[str] = mapped_column(String, default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    workspace: Mapped[Workspace] = relationship(back_populates="resumes")


class ResumeAnalysis(Base):
    __tablename__ = "resume_analyses"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    workspace_id: Mapped[str] = mapped_column(String, ForeignKey("workspaces.id"), index=True)
    resume_id: Mapped[str] = mapped_column(String, ForeignKey("resumes.id"), index=True)
    score: Mapped[float] = mapped_column(Float)
    score_breakdown_json: Mapped[str] = mapped_column(Text)
    matched_requirements_json: Mapped[str] = mapped_column(Text)
    missing_requirements_json: Mapped[str] = mapped_column(Text)
    recommendations_json: Mapped[str] = mapped_column(Text)
    scoring_version: Mapped[str] = mapped_column(String, default="1.0")
    model_name: Mapped[str] = mapped_column(String, default="deterministic")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    workspace: Mapped[Workspace] = relationship(back_populates="analyses")


class InterviewSession(Base):
    __tablename__ = "interview_sessions"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    workspace_id: Mapped[str] = mapped_column(String, ForeignKey("workspaces.id"), index=True)
    mode: Mapped[str] = mapped_column(String, default="text")
    interview_type: Mapped[str] = mapped_column(String)
    difficulty: Mapped[str] = mapped_column(String)
    status: Mapped[str] = mapped_column(String, default="created")
    question_plan_json: Mapped[str] = mapped_column(Text)
    started_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    workspace: Mapped[Workspace] = relationship(back_populates="sessions")
    questions: Mapped[list["InterviewQuestion"]] = relationship(back_populates="session", cascade="all, delete-orphan")


class InterviewQuestion(Base):
    __tablename__ = "interview_questions"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    session_id: Mapped[str] = mapped_column(String, ForeignKey("interview_sessions.id"), index=True)
    sequence_number: Mapped[int] = mapped_column(Integer)
    question_text: Mapped[str] = mapped_column(Text)
    category: Mapped[str] = mapped_column(String)
    competency: Mapped[str] = mapped_column(String)
    rubric_json: Mapped[str] = mapped_column(Text)
    session: Mapped[InterviewSession] = relationship(back_populates="questions")
    answers: Mapped[list["InterviewAnswer"]] = relationship(back_populates="question", cascade="all, delete-orphan")


class InterviewAnswer(Base):
    __tablename__ = "interview_answers"
    id: Mapped[str] = mapped_column(String, primary_key=True, default=uid)
    question_id: Mapped[str] = mapped_column(String, ForeignKey("interview_questions.id"), index=True)
    answer_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    media_reference: Mapped[str | None] = mapped_column(String, nullable=True)
    evaluation_json: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    question: Mapped[InterviewQuestion] = relationship(back_populates="answers")
