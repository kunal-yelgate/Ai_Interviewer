from app.modules.interviews.answer_evaluator import evaluate_answer


def test_answer_evaluation_has_rubric_dimensions():
    evaluation = evaluate_answer(
        "In my project, I used Python to implement an API. I tested the endpoints and improved response handling.",
        {"Relevance": 25},
    )
    assert evaluation["overall_score"] >= 0
    assert "Relevance" in evaluation["dimensions"]
    assert evaluation["sample_answer_outline"]
