"""
Semantic Skill Matching Engine

This module computes semantic similarity between
job skills and candidate skills using Sentence Transformers.

Author: India Runs AI Recruiter
"""

from functools import lru_cache
import numpy as np

from embeddings.embedder import EmbeddingGenerator


class SemanticSkillMatcher:
    """
    Computes semantic similarity between
    required job skills and candidate skills.
    """

    def __init__(self):

        self.embedder = EmbeddingGenerator()

    @lru_cache(maxsize=1000)
    def embed_skill(self, skill: str):

        return self.embedder.encode(skill)

    def cosine_similarity(self, vec1, vec2):

        return float(np.dot(vec1, vec2))

    def best_similarity(
        self,
        required_skill,
        candidate_skills
    ):

        if len(candidate_skills) == 0:
            return 0.0

        required_embedding = self.embed_skill(
            required_skill
        )

        best = 0

        for skill in candidate_skills:

            candidate_embedding = self.embed_skill(
                skill
            )

            similarity = self.cosine_similarity(
                required_embedding,
                candidate_embedding
            )

            if similarity > best:
                best = similarity

        return best

    def semantic_skill_score(
        self,
        required_skills,
        candidate_skills
    ):

        if len(required_skills) == 0:
            return 0

        similarities = []

        for skill in required_skills:

            similarities.append(

                self.best_similarity(
                    skill,
                    candidate_skills
                )

            )

        return float(np.mean(similarities))

    def explain_match(
        self,
        required_skills,
        candidate_skills
    ):

        report = []

        for skill in required_skills:

            best_skill = None

            best_score = -1

            required_embedding = self.embed_skill(
                skill
            )

            for candidate_skill in candidate_skills:

                score = self.cosine_similarity(

                    required_embedding,

                    self.embed_skill(candidate_skill)

                )

                if score > best_score:

                    best_score = score

                    best_skill = candidate_skill

            report.append({

                "required_skill": skill,

                "matched_skill": best_skill,

                "similarity": round(best_score, 3)

            })

        return report