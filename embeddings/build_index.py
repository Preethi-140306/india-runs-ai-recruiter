import json
import pickle
import faiss
import numpy as np
from tqdm import tqdm

from embeddings.embedder import EmbeddingGenerator
from features.candidate_parser import parse_candidate

DATA_FILE = "data/candidates.jsonl"

INDEX_FILE = "models/candidate_index.faiss"

METADATA_FILE = "models/candidate_metadata.pkl"

BATCH_SIZE = 512

print("=" * 60)
print("BUILDING PRODUCTION FAISS INDEX")
print("=" * 60)

embedder = EmbeddingGenerator()

candidate_metadata = []

texts = []

parsed_candidates = []

index = None

total_candidates = 0

print("\nReading candidates...\n")

with open(DATA_FILE, "r", encoding="utf-8") as f:

    for line in tqdm(f, desc="Processing"):

        if not line.strip():
            continue

        candidate_json = json.loads(line)

        candidate = parse_candidate(candidate_json)

        parsed_candidates.append(candidate)

        texts.append(candidate.semantic_profile)

        total_candidates += 1

        if len(texts) >= BATCH_SIZE:

            embeddings = embedder.encode_batch(texts)

            embeddings = np.asarray(
                embeddings,
                dtype=np.float32
            )

            if index is None:

                dimension = embeddings.shape[1]

                index = faiss.IndexFlatIP(dimension)

            index.add(embeddings)

            candidate_metadata.extend(parsed_candidates)

            texts = []

            parsed_candidates = []

if len(texts) > 0:

    embeddings = embedder.encode_batch(texts)

    embeddings = np.asarray(
        embeddings,
        dtype=np.float32
    )

    if index is None:

        dimension = embeddings.shape[1]

        index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    candidate_metadata.extend(parsed_candidates)


print("\nSaving FAISS Index...")

faiss.write_index(
    index,
    INDEX_FILE
)

print("Saving Candidate Metadata...")

with open(
    METADATA_FILE,
    "wb"
) as f:

    pickle.dump(
        candidate_metadata,
        f
    )

print("\n" + "=" * 60)
print("INDEX CREATED SUCCESSFULLY")
print("=" * 60)

print(f"Candidates Indexed : {total_candidates}")
print(f"Embedding Dimension: {index.d}")
print(f"Total Vectors      : {index.ntotal}")

print("\nGenerated Files")

print(f"✓ {INDEX_FILE}")
print(f"✓ {METADATA_FILE}")

print("=" * 60)