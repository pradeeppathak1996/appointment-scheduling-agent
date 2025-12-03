import json, os
from backend.rag.vector_store import InMemoryVectorStore

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data")

class FAQRAG:
    def __init__(self):
        self.vs = InMemoryVectorStore()
        self._load_faqs()

    def _load_faqs(self):
        path = os.path.join(DATA_DIR, "clinic_info.json")
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        docs = []
        docs.append({"id": "hours", "text": f"Clinic hours: {data.get('hours')}", "meta": {}})
        docs.append({"id": "insurance", "text": f"Insurance accepted: {', '.join(data.get('insurance', []))}", "meta": {}})
        docs.append({"id": "parking", "text": f"Parking: {data.get('parking')}", "meta": {}})
        docs.append({"id": "policies", "text": f"Policies: {data.get('policies')}", "meta": {}})
        self.vs.add_documents(docs)

    def query(self, q: str):
        results = self.vs.similarity_search(q, top_k=3)
        if not results:
            return "Sorry, I don't have that information right now. Please call the clinic."
        answers = [r["doc"]["text"] for r in results]
        return "\n\n".join(answers)
