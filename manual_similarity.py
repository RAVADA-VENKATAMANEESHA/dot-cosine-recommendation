
import math


# Function 1: Dot Product
def dot_product(vector1, vector2):

    if len(vector1) != len(vector2):
        raise ValueError("Vectors must have the same length")

    result = 0

    for i in range(len(vector1)):
        result = result + (vector1[i] * vector2[i])

    return result


# Function 2: Cosine Similarity
def cosine_similarity(vector1, vector2):

    if len(vector1) != len(vector2):
        raise ValueError("Vectors must have the same length")

    dot = dot_product(vector1, vector2)

    magnitude1 = 0
    magnitude2 = 0

    for i in range(len(vector1)):
        magnitude1 += vector1[i] ** 2
        magnitude2 += vector2[i] ** 2

    magnitude1 = math.sqrt(magnitude1)
    magnitude2 = math.sqrt(magnitude2)

    if magnitude1 == 0 or magnitude2 == 0:
        raise ValueError("Cosine similarity is undefined for zero vectors")

    return dot / (magnitude1 * magnitude2)


# Testing both functions
vector1 = [2, 3, 4]
vector2 = [1, 2, 3]

print("Dot Product:", dot_product(vector1, vector2))

print("Cosine Similarity:", cosine_similarity(vector1, vector2))
