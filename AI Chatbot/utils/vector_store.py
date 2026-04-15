from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def create_vector_store(text):
    sentences = text.split(". ")

    embeddings = model.encode(sentences)

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))

    return index, sentences

def search(query, index, sentences, k=3):
    query_vector = model.encode([query])
    distances, indices = index.search(query_vector, k)

    results = [sentences[i] for i in indices[0]]
    return " ".join(results)