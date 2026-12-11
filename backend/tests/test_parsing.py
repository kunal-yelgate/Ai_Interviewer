from app.modules.resumes.parsing import parse_resume


def test_parser_returns_sections():
    parsed = parse_resume("Python Developer\nEducation\nB.Tech University\nProjects\nBuilt a Python API")
    assert "summary" in parsed
    assert isinstance(parsed["skills"], list)
    assert any(skill["name"] == "Python" for skill in parsed["skills"])
