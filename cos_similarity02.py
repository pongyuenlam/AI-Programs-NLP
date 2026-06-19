# Calculate cosine similarity between two vectors.
# Formula: cos(θ) = (A · B) / (||A|| * ||B||)
import numpy as np
import math
def cosine_similarity(A, B):
    dot_product = A[0]*B[0]+A[1]*B[1]
    distanceA = (A[0]**2 + A[1]**2)**0.5
    distanceB = (B[0]**2 + B[1]**2)**0.5
    return dot_product/(distanceA*distanceB)
A = np.array([1, 1])
B = np.array([3, 0])
cosine_similarity_value=cosine_similarity(A,B)
print(f"Cosine similarity between {A} and {B}: {cosine_similarity_value:.2f}") 
angle_rad = math.acos(cosine_similarity_value)
angle_deg = math.degrees(angle_rad) 
print(f"Angle : {angle_deg:.0f}") 


