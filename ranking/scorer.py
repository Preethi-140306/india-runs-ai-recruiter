import json

from ranking.rules import (
    career_match_score,
    behavior_score,
    experience_score,
)

from ranking.semantic_skill_match import (
    SemanticSkillMatcher,
)

from ranking.role_match import (
    RoleMatcher,
)

with open(
    "config/job_features.json",
    "r",
    encoding="utf-8"
) as f:

    JOB = json.load(f)

with open(
    "config/ranking_config.json",
    "r",
    encoding="utf-8"
) as f:

    CONFIG = json.load(f)

WEIGHTS = CONFIG["weights"]

semantic_matcher = SemanticSkillMatcher()

role_matcher = RoleMatcher()

def final_score(candidate, semantic_similarity):
    
    semantic = float(semantic_similarity)

    semantic_skill = semantic_matcher.semantic_skill_score(

        JOB["required_skills"],

        candidate.skills

    )

    career = career_match_score(candidate)

    behaviour = behavior_score(candidate.behavior)

    experience = experience_score(
        candidate.years_of_experience
    )

    role = role_matcher.role_score(candidate)

    final = (

        semantic * 0.30 +

        semantic_skill * 0.20 +

        career * 0.20 +

        role * 0.15 +

        behaviour * 0.10 +

        experience * 0.05

    )

    return {

        "semantic": round(semantic, 3),

        "semantic_skill": round(semantic_skill, 3),

        "career": round(career, 3),

        "role": round(role, 3),

        "behavior": round(behaviour, 3),

        "experience": round(experience, 3),

        "final": round(final, 3)

    }

def print_scorecard(scores):
    """
    Pretty-print a candidate scorecard.
    """

    print("\n")

    print("=" * 60)
    print("Candidate Scorecard")
    print("=" * 60)

    print(f"Semantic Similarity : {scores['semantic']:.3f}")
    print(f"Semantic Skills     : {scores['semantic_skill']:.3f}")
    print(f"Career Match        : {scores['career']:.3f}")
    print(f"Role Compatibility  : {scores['role']:.3f}")
    print(f"Behaviour Score     : {scores['behavior']:.3f}")
    print(f"Experience Score    : {scores['experience']:.3f}")

    print("-" * 60)

    print(f"FINAL SCORE         : {scores['final']:.3f}")

    print("=" * 60)