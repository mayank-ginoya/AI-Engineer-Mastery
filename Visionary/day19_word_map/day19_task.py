# Day 19 Task: The Word Map
import math

# 1. Our miniature 'Word Embedding' map
word_map = {
    "King": [0.9, 0.9],
    "Queen": [0.85, 0.92],
    "Man": [0.8, 0.8],
    "Woman": [0.75, 0.82],
    "Apple": [0.1, 0.1]
}

# 2. Function to calculate 'Mathematical Closeness' (Euclidean Distance)
def calculate_closeness(w1, w2):
    coord1 = word_map[w1]
    coord2 = word_map[w2]
    dist = math.sqrt((coord1[0]-coord2[0])**2 + (coord1[1]-coord2[1])**2)
    return dist

# 3. Compare distances
dist_king_queen = calculate_closeness("King", "Queen")
dist_king_apple = calculate_closeness("King", "Apple")

print(f"Distance King -> Queen: {dist_king_queen:.4f}")
print(f"Distance King -> Apple: {dist_king_apple:.4f}")

if dist_king_queen < dist_king_apple:
    print("\nResult: AI correctly identifies that King is more similar to Queen than an Apple!")
