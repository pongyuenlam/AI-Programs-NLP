# Calculate cosine similarity between two vectors.
# Formula: cos(θ) = (A · B) / (||A|| * ||B||)
import numpy as np
import math
A = np.array([1, 1])
B = np.array([3, 0])
dot_product = A[0]*B[0]+A[1]*B[1]
distanceA = (A[0]**2 + A[1]**2)**0.5
distanceB = (B[0]**2 + B[1]**2)**0.5
cosine_similarity = dot_product/(distanceA*distanceB)
print(f"Cosine similarity between {A} and {B}: {cosine_similarity:.2f}") 
angle_rad = math.acos(cosine_similarity)
angle_deg = math.degrees(angle_rad) 
print(f"Angle : {angle_deg:.0f}") 

