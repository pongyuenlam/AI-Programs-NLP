from sentence_transformers import SentenceTransformer
import numpy as np
def cosine_similarity(A, B):
    dot_product = np.dot(A, B)
    distanceA = np.linalg.norm(A)
    distanceB = np.linalg.norm(B)
    return dot_product/(distanceA*distanceB)

model = SentenceTransformer('all-MiniLM-L6-v2')
sentence1 = "Where are you from?"
sentence2 = "Where are you going?"
embeddings = model.encode([sentence1, sentence2])
similarity = cosine_similarity(embeddings[0], embeddings[1])
print(f"Cosine similarity between '{sentence1}' and '{sentence2}': {similarity:.2f}")



