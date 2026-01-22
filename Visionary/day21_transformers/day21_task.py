# Day 21 Task: The Feeling Tracer
# Note: This requires 'transformers' and 'torch' installed.
# If running on Colab, it works automatically!

from transformers import pipeline

# 1. Initialize the sentiment analysis pipeline
# This downloads a pre-trained model (usually DistilBERT)
print("Initializing the Sentiment Analysis brain...")
analyzer = pipeline("sentiment-analysis")

# 2. The sentences to analyze
sentences = [
    "This AI course is the best thing I've ever found!",
    "I am having a very hard time understanding these tensors.",
    "It is great to see how far AI has come in recent years.",
    "Sometimes I feel frustrated when my code doesn't work.",
    "Cat likes to chase laser pointers but are scared of cucumbers."
]

# 3. Analyze and print
print("\n--- AI Results ---")
for text in sentences:
    result = analyzer(text)[0]
    label = result['label']
    score = result['score']
    print(f"Text: '{text}'")
    print(f"AI Feeling: {label} (Confidence: {score:.2f})\n")

# Store the last result for the checker
final_label = analyzer(sentences[1])[0]['label']
