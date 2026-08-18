from functools import lru_cache
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

@lru_cache(maxsize=1)
def model():
    return SentenceTransformer("all-MiniLM-L6-v2")

def similarity(a: str, b: str) -> float:
    vectors = model().encode([a, b], normalize_embeddings=True)
    return float(cosine_similarity([vectors[0]], [vectors[1]])[0][0])
