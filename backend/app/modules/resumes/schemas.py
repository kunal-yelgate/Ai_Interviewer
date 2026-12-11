from datetime import datetime
from pydantic import BaseModel


class ResumeResponse(BaseModel):
    id: str
    workspace_id: str
    file_type: str
    extracted_text: str
    parsed_resume_json: dict
    user_corrected_resume_json: dict
    parse_status: str
    created_at: datetime
