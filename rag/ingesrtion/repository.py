import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from pathlib import Path

current_dir = Path(__file__).resolve().parent
database_path = Path(current_dir).parent.parent / "database" / "database.txt"


def save(embedded_chunks):
    with open(database_path, "w", encoding="utf-8") as database:
        for chunk, vector  in embedded_chunks:
            vector_str = "|".join(map(str, vector))
            database.write(f"{chunk}#{vector_str}\n")


def get_relevant_chunks(request_vector, top_k):
    with open(database_path, "r", encoding="utf-8") as database:
        chunks = []
        for line in database:
            parts = line.split("#", 1)
            chunk_vector = np.fromstring(parts[1], sep="|")
            cos_sim = cosine_similarity([request_vector], [chunk_vector])[0][0]
            chunks.append((parts[0].strip(), cos_sim))
        chunks.sort(key=lambda c: c[0], reverse=True)
        return chunks[0:top_k]