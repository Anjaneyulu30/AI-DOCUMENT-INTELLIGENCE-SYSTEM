import faiss


class VectorStore:

    def __init__(self):
        self.index = None
        self.text_chunks = []

    def create_index(self, embeddings, texts):

        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatL2(dimension)

        self.index.add(embeddings)

        self.text_chunks = texts


    def search(self, query_embedding, k=5):

        if self.index is None:
            return []

        distances, indices = self.index.search(query_embedding, k)

        results = []

        for idx in indices[0]:
            if idx < len(self.text_chunks):
                results.append(self.text_chunks[idx])

        return results