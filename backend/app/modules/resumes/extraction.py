from pathlib import Path

import fitz
from docx import Document


def extract_text(file_path: str, file_type: str) -> tuple[str, str]:
    path = Path(file_path)
    if file_type == "application/pdf" or path.suffix.lower() == ".pdf":
        with fitz.open(path) as document:
            text = "\n".join(page.get_text("text") for page in document)
        if len(text.strip()) < 40:
            return "", "needs_ocr"
        return text.strip(), "completed"

    if file_type in {"application/vnd.openxmlformats-officedocument.wordprocessingml.document", "application/msword"} or path.suffix.lower() == ".docx":
        document = Document(path)
        text = "\n".join(paragraph.text for paragraph in document.paragraphs)
        if len(text.strip()) < 40:
            return text.strip(), "needs_review"
        return text.strip(), "completed"

    raise ValueError("Unsupported resume format")
