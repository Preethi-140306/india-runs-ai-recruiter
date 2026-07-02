import pickle
import faiss
import numpy as np

from embeddings.embedder import EmbeddingGenerator
from ranking.scorer import final_score
from ranking.explain import generate_reason


class CandidateShortlist:

    def __init__(self):

        print("=" * 60)
        print("Loading FAISS Index...")
        print("=" * 60)

        self.index = faiss.read_index(
            "models/candidate_index.faiss"
        )

        with open(
            "models/candidate_metadata.pkl",
            "rb"
        ) as f:

            self.candidates = pickle.load(f)

        self.embedder = EmbeddingGenerator()

        print(f"Loaded {len(self.candidates)} candidates.")

    def search(
        self,
        job_text,
        top_k=500
    ):

        """
        Retrieve Top-K semantic matches.
        """

        job_embedding = self.embedder.encode(job_text)

        job_embedding = np.array(
            [job_embedding],
            dtype=np.float32
        )

        scores, indices = self.index.search(
            job_embedding,
            top_k
        )

        retrieved = []

        for similarity, idx in zip(
            scores[0],
            indices[0]
        ):

            candidate = self.candidates[idx]

            retrieved.append(

                (

                    candidate,

                    float(similarity)

                )

            )

        return retrieved

    def rerank(
        self,
        retrieved_candidates,
        top_n=100
    ):

        """
        Apply Hybrid Ranking.
        """

        ranked = []

        for candidate, similarity in retrieved_candidates:

            scores = final_score(

                candidate,

                similarity

            )

            explanation = generate_reason(

                candidate,

                scores

            )

            ranked.append(

                {

                    "candidate": candidate,

                    "scores": scores,

                    "reason": explanation

                }

            )

        ranked.sort(

            key=lambda x: x["scores"]["final"],

            reverse=True

        )

        return ranked[:top_n]

    def shortlist(

        self,

        job_text,

        retrieve_k=500,

        top_n=100

    ):

        retrieved = self.search(

            job_text,

            retrieve_k

        )

        ranked = self.rerank(

            retrieved,

            top_n

        )

        return ranked