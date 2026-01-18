import faiss
import numpy as np


class VectorStore:
    def __init__(self):
        self.index = None
        self.texts = []
        self.dim = None

    def add(self, embedding: list[float], text: str):
        vec = np.array(embedding, dtype="float32").reshape(1, -1)

        if self.index is None:
            self.dim = vec.shape[1]
            self.index = faiss.IndexFlatL2(self.dim)

        if vec.shape[1] != self.dim:
            raise ValueError(
                f"Embedding dimension mismatch: expected {self.dim}, got {vec.shape[1]}"
            )

        self.index.add(vec)
        self.texts.append(text)

    def search(self, embedding: list[float], k: int = 3):
        if self.index is None:
            return []

        vec = np.array(embedding, dtype="float32").reshape(1, -1)
        distances, indices = self.index.search(vec, k)
        return [self.texts[i] for i in indices[0]]


# ✅ THIS LINE WAS MISSING
vector_store = VectorStore()
