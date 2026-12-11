from fastapi import APIRouter

from app.api.v1.routes import auth, users, workspaces, resumes, analyses, interviews, reports

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(workspaces.router)
api_router.include_router(resumes.router)
api_router.include_router(analyses.router)
api_router.include_router(interviews.router)
api_router.include_router(reports.router)
