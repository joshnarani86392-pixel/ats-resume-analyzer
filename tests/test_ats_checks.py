from src.ats_checks import ats_check

GOOD_RESUME = (
    "Summary Skills Experience Education Projects "
    "john@example.com +91 98765 43210 " + "word " * 250
)


def test_good_resume_scores_100():
    result = ats_check(GOOD_RESUME)
    assert result["score"] == 100
    assert result["issues"] == []


def test_short_text_is_flagged():
    result = ats_check("too short")
    assert result["score"] < 100
    assert any("too short" in i for i in result["issues"])


def test_missing_email_is_flagged():
    text = GOOD_RESUME.replace("john@example.com", "")
    result = ats_check(text)
    assert any("email" in i.lower() for i in result["issues"])


def test_missing_sections_are_listed():
    text = "Skills " + "word " * 250 + " john@example.com +91 98765 43210"
    result = ats_check(text)
    assert any("Missing standard sections" in i for i in result["issues"])