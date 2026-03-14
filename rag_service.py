from embedding_model import embed_text
from qa_model import generate_answer
from vector_store import VectorStore
from sentence_transformers import CrossEncoder


class RAGService:

    def __init__(self):
        self.vector_store = VectorStore()
        self.reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


    def chunk_text(self, text, size=200, overlap=50):

        chunks = []
        start = 0

        while start < len(text):

            end = start + size
            chunk = text[start:end]

            if chunk.strip():
                chunks.append(chunk)

            start += size - overlap

        return chunks


    def index_text(self, text):

        chunks = self.chunk_text(text)

        embeddings = embed_text(chunks)

        self.vector_store.create_index(embeddings, chunks)


    def rerank(self, question, chunks):

        pairs = [[question, chunk] for chunk in chunks]

        scores = self.reranker.predict(pairs)

        scored = list(zip(chunks, scores))

        scored.sort(key=lambda x: x[1], reverse=True)

        return [chunk for chunk, score in scored[:4]]


    def answer_from_doc(self, question):

        query_embedding = embed_text([question])

        retrieved = self.vector_store.search(query_embedding, k=8)

        if not retrieved:
            return "No relevant information found."

        best_chunks = self.rerank(question, retrieved)

        context = "\n".join(best_chunks)

        return generate_answer(question, context)