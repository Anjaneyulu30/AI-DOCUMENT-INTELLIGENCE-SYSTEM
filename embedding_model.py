from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def embed_text(texts):

    if isinstance(texts, str):
        texts = [texts]

    embeddings = model.encode(texts)

    return np.array(embeddings).astype("float32")