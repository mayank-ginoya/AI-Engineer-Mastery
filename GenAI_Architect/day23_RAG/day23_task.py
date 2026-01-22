# Day 23 Task: The Manual RAG

# 1. Our "Textbook" (Knowledge Base)
knowledge_base = [
    "GloboCorp was founded in 1995.",
    "Holiday policy: Employees get 25 days off per year.",
    "Office location: 123 Tech Lane.",
    "CEO: Sarah Smith",
    "Mission: To innovate and lead in tech solutions."
]

def simple_rag(query):
    # 2. Retrieval: Find the most relevant fact (Simple keyword search)
    retrieved_fact = "Information not found in knowledge base."
    
    keywords = ["holiday", "vacation", "founded", "location", "ceo"]
    for fact in knowledge_base:
        for word in query.lower().split():
            if word in fact.lower():
                retrieved_fact = fact
                break
    
    # 3. Augmentation: Stitch them together
    final_prompt = f"""
    You are a helpful assistant. Use the following piece of context to answer the question.
    If you don't know the answer, say 'I don't know'.
    
    CONTEXT: {retrieved_fact}
    QUESTION: {query}
    ANSWER:
    """
    return final_prompt

# 4. Test it
query = "Tell me about the holiday policy"
prompt_to_ai = simple_rag(query)
print("--- GENERATED PROMPT ---")
print(prompt_to_ai)
