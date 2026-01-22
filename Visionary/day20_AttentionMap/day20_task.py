# Day 20 Task: The Attention Map

sentence = "The big robot ate a small battery"

# 1. Attention scores for the word "ate"
# These represent how much 'attention' the model pays to other words 
# to understand the action 'ate'.
attention_scores = {
    "The": 0.05,
    "big": 0.15,
    "robot": 0.85,    # High: This is the subject (Who)
    "ate": 1.0,       # Max: Current word
    "a": 0.05,
    "small": 0.15,
    "battery": 0.80   # High: This is the object (What)
}

# 2. Find the most 'attended' word (other than "ate" itself)
top_word = ""
max_score = 0.0

for word, score in attention_scores.items():
    if word != "ate" and score > max_score:
        max_score = score
        top_word = word

print(f"The word 'ate' pays the most attention to: '{top_word}' (Score: {max_score})")

# 3. Calculate average attention (excluding self-attention)
other_scores = [s for w, s in attention_scores.items() if w != "ate"]
avg_attention = sum(other_scores) / len(other_scores)
print(f"Average connection strength to other words: {avg_attention:.2f}")
