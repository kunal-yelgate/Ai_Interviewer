import re


def evaluate_answer(answer: str, rubric: dict) -> dict:
    word_count = len(re.findall(r"\b[\w'-]+\b", answer))
    technical_words = sum(1 for word in ("example", "because", "result", "tested", "implemented", "used", "designed", "why", "how") if word in answer.lower())
    has_example = any(word in answer.lower() for word in ("for example", "in my", "project", "situation", "i "))
    specificity = min(100, 35 + word_count * 2 + technical_words * 8)
    relevance = min(100, 45 + word_count)
    clarity = 100 if 40 <= word_count <= 350 else (70 if word_count < 40 else 80)
    overall = round(relevance * 0.25 + specificity * 0.25 + clarity * 0.20 + 70 * 0.30)
    dimensions = {
        "Relevance": min(100, relevance),
        "Specificity and evidence": min(100, specificity),
        "Communication clarity": clarity,
        "Reasoning and structure": 75 if has_example else 55,
    }
    strengths = []
    gaps = []
    if word_count >= 40:
        strengths.append("The answer provides enough detail to evaluate.")
    else:
        gaps.append("Add more context and explain your reasoning.")
    if has_example:
        strengths.append("The answer includes a concrete or project-oriented example.")
    else:
        gaps.append("Include a real example; do not invent experience.")
    if word_count > 350:
        gaps.append("Keep the response focused and avoid unnecessary detail.")
    return {
        "overall_score": overall,
        "dimensions": dimensions,
        "strengths": strengths,
        "gaps": gaps,
        "next_step": "Use a concise structure: situation or context, your action, reasoning, and honest outcome.",
        "sample_answer_outline": "Example only: Context -> the task or constraint -> the approach you genuinely used -> why it worked -> result or lesson.",
    }
