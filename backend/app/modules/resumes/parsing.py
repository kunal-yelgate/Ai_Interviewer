import re


SECTION_NAMES = ("summary", "education", "skills", "experience", "projects", "certifications")


def parse_resume(text: str) -> dict:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    lower = "\n".join(lines).lower()

    def section_values(names: tuple[str, ...]) -> list[str]:
        values: list[str] = []
        for line in lines:
            lowered = line.lower()
            if any(re.search(rf"\b{re.escape(name)}\b", lowered) for name in names):
                values.append(line)
        return values

    skills = []
    known_skills = [
        "python", "javascript", "typescript", "react", "next.js", "fastapi", "sql",
        "postgresql", "mongodb", "docker", "kubernetes", "aws", "azure", "git",
        "machine learning", "langchain", "pytorch", "tensorflow", "pandas", "node.js",
        "java", "c++", "html", "css", "api", "rest",
    ]
    for skill in known_skills:
        if re.search(rf"\b{re.escape(skill)}\b", lower):
            index = lower.find(skill)
            excerpt = text[max(0, index - 70):min(len(text), index + len(skill) + 100)].strip()
            skills.append({"name": skill.title().replace("Sql", "SQL"), "evidence": excerpt, "confidence": 0.85})

    education = section_values(("education", "bachelor", "master", "b.tech", "b.e.", "university", "college"))
    experience = section_values(("experience", "intern", "engineer", "developer", "analyst"))
    projects = section_values(("project", "built", "developed", "created"))
    certifications = section_values(("certification", "certified", "certificate"))
    summary_lines = lines[: min(4, len(lines))]

    return {
        "summary": " ".join(summary_lines) if lines else None,
        "skills": skills,
        "experience": [{"description": item} for item in experience],
        "projects": [{"description": item} for item in projects],
        "education": [{"description": item} for item in education],
        "certifications": [{"description": item} for item in certifications],
        "other_sections": [],
    }
