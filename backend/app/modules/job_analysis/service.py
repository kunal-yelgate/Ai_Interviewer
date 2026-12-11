from app.modules.job_analysis.extraction import extract_job_requirements
from app.modules.job_analysis.matching import find_evidence
from app.modules.job_analysis.scoring import WEIGHTS, calculate_score


def analyze(role_title: str, job_description: str, resume_text: str, parsed: dict) -> dict:
    job = extract_job_requirements(role_title, job_description)
    requirements = []
    for requirement in job.requirements:
        evidence = find_evidence(resume_text, requirement.name)
        requirements.append({**requirement.model_dump(), "evidence": evidence})
    score, components, matched, missing = calculate_score(requirements, resume_text, parsed)

    recommendations = []
    for item in missing[:8]:
        recommendations.append({
            "priority": "high" if item["importance"] == "required" else "medium",
            "title": f"Add genuine evidence for {item['name']}",
            "detail": f"This requirement was not found clearly in your resume. Add only a real example or skill you can substantiate.",
            "grounded": True,
        })
    if len(resume_text) < 300:
        recommendations.append({
            "priority": "high",
            "title": "Improve resume extraction and detail",
            "detail": "The extracted resume text is sparse. Review the resume and add the original content before rerunning analysis.",
            "grounded": True,
        })

    keyword_present = [item["name"] for item in matched]
    keyword_absent = [item["name"] for item in missing]
    return {
        "score": score,
        "score_breakdown": {
            "components": components,
            "weights": WEIGHTS,
            "label": "Job Match Estimate",
            "caveat": "This estimate is an explainable heuristic, not an ATS score or a prediction of hiring outcomes.",
        },
        "matched_requirements": matched,
        "missing_requirements": missing,
        "keyword_coverage": {
            "present": keyword_present,
            "absent": keyword_absent,
            "weak": [],
        },
        "recommendations": recommendations,
        "scoring_version": "1.0",
        "model_name": "deterministic-v1",
    }
