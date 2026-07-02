from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class Candidate:

    candidate_id: str

    headline: str

    summary: str

    years_of_experience: float

    skills: List[str]

    career_history: List[dict]

    education: List[dict]

    behavior: Dict

    semantic_profile: str

    embedding_vector: Optional[list] = None

def parse_candidate(data):

    profile = data.get("profile", {})

    headline = profile.get("headline", "")

    summary = profile.get("summary", "")

    years = profile.get("years_of_experience", 0)

    skills = [
        skill.get("name", "")
        for skill in data.get("skills", [])
    ]

    skills_summary = ", ".join(skills)

    career = data.get("career_history", [])

    career_summary = ""

    career_text = ""

    companies = []

    industries = []

    roles = []

    for job in career:

        company = job.get("company", "")

        title = job.get("title", "")

        industry = job.get("industry", "")

        description = job.get("description", "")

        companies.append(company)

        industries.append(industry)

        roles.append(title)

        career_text += description + " "

        career_summary += f"""

Role:
{title}

Company:
{company}

Industry:
{industry}

Description:
{description}

"""

    education = data.get("education", [])

    education_summary = ""

    for edu in education:

        education_summary += f"""

Degree:
{edu.get('degree','')}

Field:
{edu.get('field_of_study','')}

Institution:
{edu.get('institution','')}

"""

    behavior = data.get("redrob_signals", {})

    behavior_summary = f"""

Open To Work:
{behavior.get('open_to_work_flag')}

Recruiter Response Rate:
{behavior.get('recruiter_response_rate')}

Github Activity:
{behavior.get('github_activity_score')}

Notice Period:
{behavior.get('notice_period_days')} Days

Preferred Work Mode:
{behavior.get('preferred_work_mode')}

"""

    keywords = [

        "recommendation",

        "retrieval",

        "ranking",

        "embedding",

        "search",

        "vector",

        "feature",

        "pipeline",

        "ml",

        "machine learning",

        "ai",

        "nlp",

        "llm",

        "transformer",

        "spark",

        "kafka",

        "airflow",

        "python"

    ]

    career_keywords = []

    career_lower = career_text.lower()

    for word in keywords:

        if word in career_lower:

            career_keywords.append(word)

    career_highlights = ", ".join(career_keywords)

    # ======================================================
    # Semantic Profile
    # ======================================================

    semantic_profile = f"""

===================================================

CANDIDATE PROFESSIONAL PROFILE

===================================================

CURRENT ROLE

{headline}

---------------------------------------------------

YEARS OF EXPERIENCE

{years}

---------------------------------------------------

CURRENT COMPANIES

{', '.join(companies)}

---------------------------------------------------

PREVIOUS ROLES

{', '.join(roles)}

---------------------------------------------------

INDUSTRIES

{', '.join(industries)}

---------------------------------------------------

CORE TECHNICAL SKILLS

{skills_summary}

---------------------------------------------------

CAREER HIGHLIGHTS

{career_highlights}

---------------------------------------------------

CAREER EXPERIENCE

{career_summary}

---------------------------------------------------

PROFESSIONAL SUMMARY

{summary}

---------------------------------------------------

EDUCATION

{education_summary}

---------------------------------------------------

HIRING SIGNALS

Open To Work : {behavior.get('open_to_work_flag')}

Github Activity : {behavior.get('github_activity_score')}

Recruiter Response Rate : {behavior.get('recruiter_response_rate')}

Notice Period : {behavior.get('notice_period_days')} Days

Preferred Work Mode : {behavior.get('preferred_work_mode')}

"""

    # ======================================================
    # Return Candidate Object
    # ======================================================

    return Candidate(

        candidate_id=data.get("candidate_id",""),

        headline=headline,

        summary=summary,

        years_of_experience=years,

        skills=skills,

        career_history=career,

        education=education,

        behavior=behavior,

        semantic_profile=semantic_profile.strip(),

        embedding_vector=None
    )