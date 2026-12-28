
from manual_similarity import dot_product


# User preferences for four movies
users = {
    "User A": [5, 4, 0, 1],
    "User B": [4, 5, 0, 1],
    "User C": [0, 1, 5, 4],
    "User D": [5, 3, 1, 0]
}


# Function to find similar users
def recommend_similar_users(target_user):

    target_vector = users[target_user]

    similarity_scores = {}

    for user, vector in users.items():

        if user != target_user:

            score = dot_product(target_vector, vector)

            similarity_scores[user] = score

    # Sort users based on similarity score
    sorted_users = sorted(
        similarity_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return sorted_users


# Test the recommendation system
target_user = "User A"

recommendations = recommend_similar_users(target_user)

print("Target User:", target_user)

print("\nSimilar Users:")

for user, score in recommendations:
    print(user, "Similarity Score:", score)
