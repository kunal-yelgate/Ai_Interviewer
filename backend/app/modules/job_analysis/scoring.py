WEIGHTS = {
    "required_skill_coverage": 35,
    "preferred_skill_coverage": 15,
    "experience_alignment": 20,
    "education_alignment": 10,
    "project_relevance": 10,
    "readability": 10,
}


def calculate_score(requirements: list[dict], resume_text: str, parsed: dict) -> tuple[int, dict, list[dict], list[dict]]:
    matched: list[dict] = []
    missing: list[dict] = []
    required = [item for item in requirements if item["importance"] == "required"]
    preferred = [item for item in requirements if item["importance"] == "preferred"]

    for item in requirements:
        evidence = item.get("evidence", [])
        if evidence:
            matched.append({**item, "status": "matched"})
        else:
            missing.append({**item, "status": "missing_or_weak"})

    def coverage(items: list[dict]) -> float:
        if not items:
            return 100.0
        return 100 * sum(1 for item in items if item.get("evidence")) / len(items)

    required_score = coverage(required)
    preferred_score = coverage(preferred)
    resume_lower = resume_text.lower()
    role_terms = [item["name"].lower() for item in requirements if item["name"]]
    experience_score = min(100, sum(12 for term in role_terms if term in resume_lower))
    education_present = bool(parsed.get("education"))
    education_score = 85 if education_present else 45
    project_score = min(100, len(parsed.get("projects", [])) * 25 + (20 if parsed.get("projects") else 0))
    readability_score = 100
    if len(resume_text) < 300:
        readability_score -= 35
    if not parsed.get("skills"):
        readability_score -= 25
    readability_score = max(0, readability_score)

    components = {
        "required_skill_coverage": round(required_score),
        "preferred_skill_coverage": round(preferred_score),
        "experience_alignment": round(experience_score),
        "education_alignment": education_score,
        "project_relevance": project_score,
        "readability": readability_score,
    }
    total = round(sum(components[name] * WEIGHTS[name] / 100 for name in WEIGHTS))
    return total, components, matched, missing
