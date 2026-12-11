import re


def build_question_plan(role: str, job_description: str, resume_text: str, interview_type: str, difficulty: str, count: int) -> list[dict]:
    terms = list(dict.fromkeys(re.findall(r"\b[A-Z][A-Za-z0-9+#.-]{2,}\b", job_description)))[:5]
    term = terms[0] if terms else role
    plans = []
    if interview_type in ("technical", "mixed"):
        plans.append({
            "question_text": f"Explain how you would approach a typical {role} task using {term}.",
            "category": "technical",
            "competency": term,
            "rubric": {"Relevance": 25, "Technical/domain correctness": 30, "Reasoning": 25, "Evidence": 20},
        })
    if interview_type in ("behavioural", "mixed"):
        plans.append({
            "question_text": "Tell me about a real project challenge you faced. Describe the situation, your action, and the result.",
            "category": "behavioural",
            "competency": "Problem solving",
            "rubric": {"Relevance": 25, "Specific situation": 20, "Actions": 30, "Result": 15, "Communication": 10},
        })
    plans.append({
        "question_text": f"What relevant experience or project evidence demonstrates your readiness for the {role} role?",
        "category": "role-specific",
        "competency": "Role fit",
        "rubric": {"Relevance": 30, "Evidence": 25, "Reasoning": 20, "Communication": 25},
    })
    plans.append({
        "question_text": "How would you learn a new requirement you have not used before, and how would you verify your solution?",
        "category": "technical" if interview_type == "technical" else "behavioural",
        "competency": "Learning and adaptability",
        "rubric": {"Relevance": 25, "Reasoning": 30, "Structure": 20, "Evidence": 25},
    })
    return plans[:count]
