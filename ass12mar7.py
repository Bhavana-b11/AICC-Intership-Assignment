import numpy as np
from sklearn.neighbors import NearestNeighbors

# Step 1: Create a small dataset (Users vs Movie Ratings)
# Rows = Users, Columns = Movies
ratings = np.array([
    [5, 4, 0],   # User A (likes Movie1, Movie2, not watched Movie3)
    [4, 5, 0],   # User B (similar to A)
    [1, 1, 5],   # User C (different taste, likes Movie3)
    [0, 2, 4]    # User D (closer to C)
])

# Step 2: Fit KNN model
model = NearestNeighbors(n_neighbors=2, metric='euclidean')
model.fit(ratings)

# Step 3: Find neighbors for User A
distances, indices = model.kneighbors([ratings[0]])
print("Nearest neighbors for User A:", indices)

# Step 4: Data Story
print("\n--- Data Story ---")
print("User A and User B have similar ratings (both love Movie1 & Movie2).")
print("KNN groups them together, so if User B watches a new movie, Netflix can recommend it to User A.")
print("User C and D form another cluster, since they both prefer Movie3.")
