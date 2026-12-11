import re
from app.modules.job_analysis.schemas import JobRequirements, Requirement


KNOWN_TERMS = [
    ("Python", "technical_skill"),
    ("JavaScript", "technical_skill"),
    ("TypeScript", "technical_skill"),
    ("React", "technical_skill"),
    ("FastAPI", "technical_skill"),
    ("SQL", "technical_skill"),
    ("PostgreSQL", "technical_skill"),
    ("Docker", "technical_skill"),
    ("Kubernetes", "technical_skill"),
    ("AWS", "cloud"),
    ("Azure", "cloud"),
    ("Git", "tool"),
    ("REST APIs", "technical_skill"),
    ("Machine Learning", "technical_skill"),
    ("Communication", "soft_skill"),
    ("Leadership", "soft_skill"),
]


def extract_job_requirements(role: str, description: str) -> JobRequirements:
    lower = description.lower()
    requirements: list[Requirement] = []
    lines = [line.strip() for line in description.splitlines() if line.strip()]
    for name, category in KNOWN_TERMS:
        if re.search(rf"\b{re.escape(name.lower())}\b", lower):
            required = "preferred" if re.search(rf"\b(preferred|nice to have|bonus)\b[^.]*\b{re.escape(name.lower())}\b", lower) else "required"
            context = next((line[:220] for line in lines if name.lower() in line.lower()), f"Referenced in the job description for {role}")
            requirements.append(Requirement(name=name, importance=required, category=category, description=context))
    if not requirements:
        words = re.findall(r"[A-Za-z][A-Za-z0-9+#.-]{2,}", description)
        seen: set[str] = set()
        for word in words:
            normalized = word.strip(".,")
            key = normalized.lower()
            if key not in seen and len(normalized) >= 4:
                seen.add(key)
                requirements.append(Requirement(name=normalized, importance="required", category="domain", description=f"Responsibility or qualification mentioned in the job description"))
            if len(requirements) >= 12:
                break
    return JobRequirements(role=role, requirements=requirements)
