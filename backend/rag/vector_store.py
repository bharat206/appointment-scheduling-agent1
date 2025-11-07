class SimpleVectorStore:
    def __init__(self, data):
        # flatten all FAQ sections into text pieces
        self.pieces = []
        for k,v in data.items():
            self.pieces.append((k, str(v)))
    def query(self, q):
        ql = q.lower()
        results = []
        for k,text in self.pieces:
            if any(tok in text.lower() for tok in ql.split() if len(tok)>3):
                results.append({k: text})
        return results[:3]