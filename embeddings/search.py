import faiss
import pickle

from embeddings.embedder import EmbeddingGenerator

index = faiss.read_index(
    "models/candidate_index.faiss"
)

with open(
    "models/candidate_metadata.pkl",
    "rb"
) as f:

    candidates = pickle.load(f)

embedder = EmbeddingGenerator()

query = """
Senior AI Engineer

Embeddings

Retrieval

Ranking

Vector Databases

Python

"""

query_vector = embedder.encode(query)

scores, indices = index.search(
    query_vector.reshape(1, -1),
    5
)

print("=" * 70)
print("TOP MATCHES")
print("=" * 70)

for score, idx in zip(scores[0], indices[0]):

    candidate = candidates[idx]

    print()

    print(candidate.headline)

    print("Similarity:", round(float(score), 4))

    print(candidate.years_of_experience)