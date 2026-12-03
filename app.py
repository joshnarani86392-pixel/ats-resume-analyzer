import streamlit as st

from src.ats_checks import ats_check
from src.llm import analyze
from src.parser import extract_text
from src.rag import GuidelineRetriever

st.set_page_config(page_title="AI ATS Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI-Powered ATS Resume Analyzer")
st.caption("Upload your resume, paste a job description, and get skill gaps, ATS checks and improvement tips.")


@st.cache_resource
def get_retriever() -> GuidelineRetriever:
    return GuidelineRetriever()


left, right = st.columns(2)
with left:
    file = st.file_uploader("Upload resume (PDF or DOCX)", type=["pdf", "docx"])
with right:
    jd = st.text_area("Paste the job description", height=200)

if st.button("Analyze", type="primary"):
    if not file or not jd.strip():
        st.warning("Please upload a resume and paste a job description.")
        st.stop()

    try:
        resume = extract_text(file, file.name)
    except Exception as e:
        st.error(f"Could not read the resume: {e}")
        st.stop()

    with st.spinner("Analyzing your resume..."):
        try:
            ats = ats_check(resume)
            context = get_retriever().retrieve(jd)
            result = analyze(resume, jd, context)
        except Exception as e:
            st.error(f"Analysis failed: {e}")
            st.stop()

    m1, m2 = st.columns(2)
    m1.metric("Job Match Score", f"{result.get('match_score', 0)}%")
    m2.metric("ATS Compatibility", f"{ats['score']}%")

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("✅ Matched skills")
        st.write(", ".join(result.get("matched_skills", [])) or "None found")
    with c2:
        st.subheader("❌ Missing skills")
        st.write(", ".join(result.get("missing_skills", [])) or "None 🎉")

    st.subheader("💡 Suggestions")
    for s in result.get("suggestions", []):
        st.markdown(f"- {s}")

    st.subheader("✍️ Improved bullet points")
    st.caption("Replace any [placeholders] with your real numbers.")
    for b in result.get("rewritten_bullets", []):
        st.markdown(f"- {b}")

    st.subheader("🤖 ATS compatibility checks")
    st.write("Sections detected:", ", ".join(ats["sections_found"]) or "none")
    if ats["issues"]:
        for issue in ats["issues"]:
            st.warning(issue)
    else:
        st.success("No ATS formatting issues detected.")

    with st.expander("Retrieved resume guidelines (RAG context)"):
        st.text(context)