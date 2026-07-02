def generate_reason(candidate, scores):

    headline = candidate.headline

    years = round(candidate.years_of_experience, 1)

    behavior = candidate.behavior

    response_rate = behavior.get(
        "recruiter_response_rate",
        0
    )

    github = behavior.get(
        "github_activity_score",
        0
    )

    notice = behavior.get(
        "notice_period_days",
        "NA"
    )

    open_to_work = behavior.get(
        "open_to_work_flag",
        False
    )

    semantic = scores["semantic"]

    role = scores["role"]

    career = scores["career"]

    skill = scores["semantic_skill"]

    reasons = []

    reasons.append(f"{headline}")

    reasons.append(f"{years} yrs")

    if role >= 0.80:
        reasons.append("strong AI role")

    elif role >= 0.60:
        reasons.append("related AI role")

    if semantic >= 0.60:
        reasons.append("excellent semantic match")

    elif semantic >= 0.40:
        reasons.append("good semantic match")

    if skill >= 0.60:
        reasons.append("strong skill match")

    elif skill >= 0.40:
        reasons.append("relevant skills")

    if career >= 0.70:
        reasons.append("production AI experience")

    elif career >= 0.40:
        reasons.append("relevant project experience")

    reasons.append(
        f"response {response_rate:.2f}"
    )

    if github >= 7:
        reasons.append("active GitHub")

    if open_to_work:
        reasons.append("open to work")

    if notice != "NA" and notice <= 30:
        reasons.append("short notice")

    return "; ".join(reasons) + "."