import re


class RoleMatcher:

    def __init__(self):

        self.role_weights = {

            "ai engineer": 1.00,
            "machine learning engineer": 1.00,
            "ml engineer": 0.98,
            "deep learning engineer": 0.98,
            "nlp engineer": 0.97,
            "llm engineer": 0.97,
            "recommendation engineer": 0.96,
            "retrieval engineer": 0.95,
            "search engineer": 0.95,
            "applied scientist": 0.94,
            "research engineer": 0.92,
            "backend engineer": 0.88,
            "software engineer": 0.84,
            "data scientist": 0.90,
            "data engineer": 0.82,
            "analytics engineer": 0.80,
            "backend developer": 0.82,
            "python developer": 0.75,
            "full stack engineer": 0.60,
            "devops engineer": 0.55,

        }

        self.negative_roles = {

            "mechanical engineer",
            "civil engineer",
            "electrical engineer",
            "marketing manager",
            "marketing",
            "sales",
            "accountant",
            "finance",
            "human resources",
            "hr",
            "customer support",
            "operations manager",
            "teacher",
            "doctor"

        }

    def clean(self, text):

        if text is None:
            return ""

        return re.sub(r"[^a-zA-Z ]", " ", text.lower())

    def build_profile(self, candidate):

        headline = self.clean(candidate.headline)

        summary = self.clean(candidate.summary)

        career = " ".join(
            job["title"] for job in candidate.career_history
        )

        career = self.clean(career)

        return f"{headline} {summary} {career}"

    def role_score(self, candidate):

        profile = self.build_profile(candidate)

        # Strong negative profiles

        for role in self.negative_roles:

            if role in profile:
                return 0.10

        best_score = 0

        for role, weight in self.role_weights.items():

            if role in profile:

                best_score = max(best_score, weight)


        ai_keywords = [

            "retrieval",

            "recommendation",

            "embedding",

            "ranking",

            "vector",

            "faiss",

            "milvus",

            "machine learning",

            "deep learning",

            "transformer",

            "llm"

        ]

        bonus = 0

        for keyword in ai_keywords:

            if keyword in profile:

                bonus += 0.02

        final_score = min(best_score + bonus, 1.0)

        if final_score == 0:
            return 0.20

        return round(final_score, 3)