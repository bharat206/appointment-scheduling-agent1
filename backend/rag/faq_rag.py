import json, os
from backend.rag.vector_store import SimpleVectorStore
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data")
FAQ_FILE = os.path.join(DATA_PATH, "clinic_info.json")

class FAQRAG:
    def __init__(self):
        with open(FAQ_FILE) as f:
            self.data = json.load(f)
        self.store = SimpleVectorStore(self.data)

    def answer(self, question: str):
        # very simple retrieval by keyword matching
        hits = self.store.query(question)
        if hits:
            return hits
        return "I'm sorry — I don't have a precise answer. Please call the clinic at +1-555-123-4567."