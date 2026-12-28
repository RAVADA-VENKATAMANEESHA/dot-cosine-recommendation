
import time
import numpy as np

from manual_similarity import dot_product, cosine_similarity
from numpy_similarity import numpy_dot_product, numpy_cosine_similarity


# Create large vectors
vector1 = [i for i in range(1, 10001)]
vector2 = [i * 2 for i in range(1, 10001)]

# Convert lists into NumPy arrays
array1 = np.array(vector1)
array2 = np.array(vector2)

# Compare Dot Product results
print("Manual Dot Product:", dot_product(vector1, vector2))
print("NumPy Dot Product:", numpy_dot_product(array1, array2))

# Compare Cosine Similarity results
print("Manual Cosine Similarity:", cosine_similarity(vector1, vector2))
print("NumPy Cosine Similarity:", numpy_cosine_similarity(array1, array2))


# Measure Manual Dot Product execution time
start = time.perf_counter()

for _ in range(100):
    dot_product(vector1, vector2)

manual_time = time.perf_counter() - start


# Measure NumPy Dot Product execution time
start = time.perf_counter()

for _ in range(100):
    numpy_dot_product(array1, array2)

numpy_time = time.perf_counter() - start


# Display execution times
print("\nPerformance Comparison")
print("Manual Python Time:", manual_time, "seconds")
print("NumPy Time:", numpy_time, "seconds")
