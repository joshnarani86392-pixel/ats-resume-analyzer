import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
)
MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

SYSTEM_PROMPT = """You are an expert ATS system and technical recruiter.
Compare the resume to the job description. Respond ONLY with valid JSON in this format:
{
  "match_score": <integer 0-100>,
  "resume_skills": ["..."],
  "required_skills": ["..."],
  "matched_skills": ["..."],
  "missing_skills": ["..."],
  "suggestions": ["specific, actionable improvements"],
  "rewritten_bullets": ["improved versions of weak resume bullets"]
}
Rules:
- Only use facts present in the resume. Never invent experience, tools, or metrics.
- In rewritten_bullets, do NOT make up numbers. Where a metric would help, use a placeholder like [X%] or [N users] for the candidate to fill in with real data."""


def analyze(resume: str, jd: str, context: str = "") -> dict:
    user_msg = (
        f"RESUME:\n{resume}\n\n"
        f"JOB DESCRIPTION:\n{jd}\n\n"
        f"REFERENCE GUIDELINES:\n{context}"
    )
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_msg},
        ],
        response_format={"type": "json_object"},
        temperature=0.2,
    )
    return json.loads(response.choices[0].message.content)