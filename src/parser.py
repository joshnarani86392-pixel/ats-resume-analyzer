from pypdf import PdfReader
from docx import Document


def extract_text(file, filename: str) -> str:
    name = filename.lower()
    if name.endswith(".pdf"):
        reader = PdfReader(file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if name.endswith(".docx"):
        return "\n".join(p.text for p in Document(file).paragraphs)
    raise ValueError("Unsupported file type. Use PDF or DOCX.")