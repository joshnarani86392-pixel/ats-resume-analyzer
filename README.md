@'
# AI-Powered ATS Resume Analyzer

![CI](https://github.com/joshnarani86392-pixel/ats-resume-analyzer/actions/workflows/ci.yml/badge.svg)

Upload a resume, paste a job description, and get a job match score, skill gaps,
ATS compatibility checks, and improvement suggestions.

## Features
- Resume parsing for PDF and DOCX
- LLM-based skill extraction and resume-vs-job-description gap analysis
- RAG: retrieves relevant resume-writing guidelines (local sentence-transformers
  embeddings + cosine similarity) and passes them to the LLM as context
- Rule-based ATS checks (standard sections, contact info, text extractability)
- Prompt design that avoids invented metrics: rewritten bullets use placeholders
- Streamlit UI, unit tests, GitHub Actions CI, Dockerfile

## How it works
1. The resume (PDF/DOCX) is parsed into text.
2. The job description is embedded and the most relevant guidelines are retrieved.
3. Resume + job description + guidelines go to the LLM, which returns structured JSON.
4. Rule-based ATS checks run on the resume text.
5. Streamlit displays scores, skill gaps, suggestions and improved bullets.

## Tech stack
Python, Streamlit, OpenAI-compatible LLM API (Groq), sentence-transformers,
pypdf, python-docx, pytest, GitHub Actions, Docker

## Setup
```bash
git clone https://github.com/joshnarani86392-pixel/ats-resume-analyzer.git
cd ats-resume-analyzer
python -m venv venv
venv\Scripts\activate        # Windows (use source venv/bin/activate on Mac/Linux)
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, add your API key, then run:

```bash
streamlit run app.py
```

## Docker
```bash
docker build -t ats-analyzer .
docker run -p 8501:8501 --env-file .env ats-analyzer
```

## Tests
```bash
python -m pytest
```

## Limitations
- ATS checks are heuristic and do not replace a real vendor ATS
- Match scores come from an LLM and are indicative, not exact
- Scanned (image-only) PDFs are not supported
'@ | Set-Content README.md -Encoding UTF8

![Screenshot](docs/screenshot.png)