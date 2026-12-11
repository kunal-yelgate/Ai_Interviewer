from app.modules.job_analysis.scoring import calculate_score


def test_scoring_reproducible():
    requirements = [
        {"name": "Python", "importance": "required", "evidence": ["Built a Python API"]},
        {"name": "Docker", "importance": "preferred", "evidence": []},
    ]
    score, components, matched, missing = calculate_score(requirements, "Built a Python API", {"projects": [{"description": "API"}], "education": [{"description": "degree"}], "skills": [{"name": "Python"}]})
    assert 0 <= score <= 100
    assert components["required_skill_coverage"] == 100
    assert len(matched) == 1
    assert len(missing) == 1
