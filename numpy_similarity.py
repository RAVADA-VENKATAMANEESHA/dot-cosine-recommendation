
import numpy as np


# Function 1: Dot Product using NumPy
def numpy_dot_product(vector1, vector2):

    if len(vector1) != len(vector2):
        raise ValueError("Vectors must have the same length")

    return np.dot(vector1, vector2)


# Function 2: Cosine Similarity using NumPy
def numpy_cosine_similarity(vector1, vector2):

    vector1 = np.array(vector1)
    vector2 = np.array(vector2)

    if vector1.shape != vector2.shape:
        raise ValueError("Vectors must have the same shape")

    magnitude1 = np.linalg.norm(vector1)
    magnitude2 = np.linalg.norm(vector2)

    if magnitude1 == 0 or magnitude2 == 0:
        raise ValueError("Cosine similarity is undefined for zero vectors")

    dot = np.dot(vector1, vector2)

    return dot / (magnitude1 * magnitude2)


# Testing both functions
vector1 = [2, 3, 4]
vector2 = [1, 2, 3]

print("NumPy Dot Product:", numpy_dot_product(vector1, vector2))

print("NumPy Cosine Similarity:",
      numpy_cosine_similarity(vector1, vector2))
