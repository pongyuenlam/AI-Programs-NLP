# Calculate cosine similarity between two vectors.
# Formula: cos(θ) = (A · B) / (||A|| * ||B||)
import numpy as np
import math
def cosine_similarity(A, B):
    dot_product = np.dot(A, B)
    distanceA = np.linalg.norm(A)
    distanceB = np.linalg.norm(B)
    return dot_product/(distanceA*distanceB)
A = np.array([1, 1])
B = np.array([3, 0])
cosine_similarity_value=cosine_similarity(A,B)
print(f"Cosine similarity between {A} and {B}: {cosine_similarity_value:.2f}") 
angle_rad = math.acos(cosine_similarity_value)
angle_deg = math.degrees(angle_rad) 
print(f"Angle : {angle_deg:.0f}") 


