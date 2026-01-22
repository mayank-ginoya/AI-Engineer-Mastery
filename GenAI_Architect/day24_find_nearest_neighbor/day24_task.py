# Day 24 Task: The Mini-Librarian
import math

# 1. Our "Documents" and their "Meaning Coordinates" (Vectors)
doc_vectors = {
    "Rules for Soccer": [0.9, 0.1],   # Sports (High X, Low Y)
    "Recipe for Pizza": [0.1, 0.9],   # Food (Low X, High Y)
    "History of Rome": [-0.8, -0.8],   # History (Negative X, Negative Y)
    "Guide to Basketball": [0.85, 0.15], # Sports (High X, Low Y)
    "Pasta Cooking Tips": [0.2, 0.95]  # Food (Low X, High Y)
}

# 2. Our Search Query: "Looking for something to cook"
# We turn this query into a coordinate (Simulated Embedding)
query_vector = [0.2, 0.85] 

def find_nearest_neighbor(query, database):
    best_doc = ""
    min_dist = float('inf')
    
    for doc, vector in database.items():
        # Calculate distance
        dist = math.sqrt((query[0]-vector[0])**2 + (query[1]-vector[1])**2)
        print(f"Distance to '{doc}': {dist:.4f}")
        
        if dist < min_dist:
            min_dist = dist
            best_doc = doc
            
    return best_doc

# 3. Find the result
result = find_nearest_neighbor(query_vector, doc_vectors)
print(f"\nAI Search Result: The most relevant document is '{result}'")
