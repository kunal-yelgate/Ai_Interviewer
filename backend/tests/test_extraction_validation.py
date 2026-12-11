import pytest
from app.modules.resumes.extraction import extract_text


def test_extraction_rejects_unsupported_format(tmp_path):
    path = tmp_path / "resume.txt"
    path.write_text("text")
    with pytest.raises(ValueError):
        extract_text(str(path), "text/plain")
