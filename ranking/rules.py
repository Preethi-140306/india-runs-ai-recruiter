import json

with open("config/ranking_config.json", "r") as f:
    CONFIG = json.load(f)

CAREER_KEYWORDS = CONFIG["career_keywords"]

def experience_score(years):

    if 5 <= years <= 9:
        return 1.0

    if years < 5:
        return years / 5

    return max(0.5, 1 - ((years - 9) * 0.05))

def skill_match_score(candidate_skills, required_skills):

    candidate = {
        skill.lower()
        for skill in candidate_skills
    }

    required = {
        skill.lower()
        for skill in required_skills
    }

    matched = candidate.intersection(required)

    if len(required) == 0:
        return 0

    return len(matched) / len(required)

def career_match_score(candidate):

    profile = candidate.semantic_profile.lower()

    matches = 0

    for keyword in CAREER_KEYWORDS:

        if keyword in profile:

            matches += 1

    return matches / len(CAREER_KEYWORDS)

def behavior_score(behavior):

    score = 0

    if behavior.get("open_to_work_flag"):
        score += 0.25

    score += min(
        behavior.get("recruiter_response_rate", 0),
        1
    ) * 0.25

    score += min(
        behavior.get("github_activity_score", 0) / 10,
        1
    ) * 0.25

    notice = behavior.get(
        "notice_period_days",
        90
    )

    if notice <= 30:
        score += 0.25

    elif notice <= 60:
        score += 0.20

    elif notice <= 90:
        score += 0.15

    else:
        score += 0.10

    return score