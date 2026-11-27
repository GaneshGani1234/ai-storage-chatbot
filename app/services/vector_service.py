import faiss
import numpy as np
import os

from app.services.embedding_service import embed_texts, embed_query

VECTOR_PATH = "data/vectorstore/index.faiss"
TEXT_PATH = "data/vectorstore/texts.npy"

def create_vectorstore(chunks):
    os.makedirs("data/vectorstore", exist_ok=True)

    embeddings = embed_texts(chunks)
    embeddings = np.array(embeddings).astype("float32")

    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)

    faiss.write_index(index, VECTOR_PATH)
    np.save(TEXT_PATH, np.array(chunks, dtype=object))

def search(query, top_k=3):
    if not os.path.exists(VECTOR_PATH) or not os.path.exists(TEXT_PATH):
        return []

    index = faiss.read_index(VECTOR_PATH)
    texts = np.load(TEXT_PATH, allow_pickle=True)

    query_vec = np.array([embed_query(query)]).astype("float32")
    _, I = index.search(query_vec, top_k)

    results = []
    for i in I[0]:
        if i != -1:
            results.append(str(texts[i]))
    return results