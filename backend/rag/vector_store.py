from typing import List, Dict
import numpy as np
from backend.rag.embeddings import embed_texts

class InMemoryVectorStore:
    def __init__(self):
        self.docs = []
        self.vectors = None

    def add_documents(self, docs: List[Dict]):
        texts = [d["text"] for d in docs]
        vecs = embed_texts(texts)
        self.docs.extend(docs)
        if self.vectors is None:
            self.vectors = vecs
        else:
            self.vectors = np.vstack([self.vectors, vecs])

    def similarity_search(self, query: str, top_k: int = 3):
        qv = embed_texts([query])[0]
        if self.vectors is None:
            return []
        scores = (self.vectors @ qv)
        idx = list(reversedscores_indices := list(scores.argsort()[-top_k:][::-1]))
        results = []
        for i in idx:
            results.append({"doc": self.docs[i], "score": float(scores[i])})
        return results
