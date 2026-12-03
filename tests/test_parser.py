import pytest
from docx import Document

from src.parser import extract_text


def test_extract_text_from_docx(tmp_path):
    path = tmp_path / "resume.docx"
    doc = Document()
    doc.add_paragraph("Python Developer")
    doc.add_paragraph("Skills: Docker, AWS")
    doc.save(path)

    with open(path, "rb") as f:
        text = extract_text(f, "resume.docx")

    assert "Python Developer" in text
    assert "Docker" in text


def test_unsupported_file_type_raises():
    with pytest.raises(ValueError):
        extract_text(None, "resume.txt")