import os

import numpy as np
from sentence_transformers import SentenceTransformer

_MODEL_NAME = "all-MiniLM-L6-v2"


class GuidelineRetriever:
    def __init__(self, path: str = "data/guidelines.txt"):
        if not os.path.exists(path):
            raise FileNotFoundError(f"Guidelines file not found: {path}")
        self.model = SentenceTransformer(_MODEL_NAME)
        with open(path, encoding="utf-8") as f:
            self.chunks = [c.strip() for c in f.read().split("\n\n") if c.strip()]
        self.vectors = self.model.encode(self.chunks, normalize_embeddings=True)

    def retrieve(self, query: str, k: int = 4) -> str:
        q = self.model.encode([query], normalize_embeddings=True)[0]
        scores = self.vectors @ q  # cosine similarity (vectors are normalized)
        top = np.argsort(scores)[::-1][:k]
        return "\n".join(f"- {self.chunks[i]}" for i in top)