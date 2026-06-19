from sentence_transformers import SentenceTransformer
import numpy as np
model = SentenceTransformer('BAAI/bge-m3')
sentences=["I love to eat apple", "Apple designs iPhone", "Both Apple and Orange are fruits"]
user_question = "Which company designs iPhone?"
sentence_embeddings = model.encode(sentences)
question_embedding = model.encode(user_question)
print(sentence_embeddings.shape)
print(question_embedding.shape)
print(np.linalg.norm(sentence_embeddings, axis=1))

