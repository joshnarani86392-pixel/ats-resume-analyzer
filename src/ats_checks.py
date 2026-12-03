import re

STANDARD_SECTIONS = ["experience", "education", "skills", "projects", "summary"]
REQUIRED_SECTIONS = ["experience", "education", "skills"]


def ats_check(resume_text: str) -> dict:
    text = resume_text.lower()
    found = [s for s in STANDARD_SECTIONS if s in text]
    issues = []

    if len(resume_text.split()) < 200:
        issues.append("Resume looks too short, or text extraction failed (possibly an image-based PDF).")

    if not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", resume_text):
        issues.append("No email address detected.")

    if not re.search(r"\+?\d[\d\s-]{8,}", resume_text):
        issues.append("No phone number detected.")

    missing = [s for s in REQUIRED_SECTIONS if s not in found]
    if missing:
        issues.append(f"Missing standard sections: {', '.join(missing)}")

    score = max(0, 100 - 20 * len(issues))
    return {"score": score, "sections_found": found, "issues": issues}