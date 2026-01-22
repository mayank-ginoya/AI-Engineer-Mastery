# Week 4 Milestone: Personalized RAG Chatbot 🤖🔍
# Objective: Build a complete RAG flow with simulated LLM & Vector DB

import time

# 1. Knowledge Base (Private Data)
company_handbook = {
    "vacation": "Employees get unlimited PTO (subject to manager approval).",
    "remote": "The company is 100% remote-first since 2020.",
    "benefits": "We offer health, dental, and a $500 yearly learning budget."
}

def mock_embedding_search(query):
    """Simulates searching a Vector Database by finding keremoteywords."""
    for key in company_handbook:
        if key in query.lower():
            return company_handbook[key]
    return "No specific information found in the handbook."

def mock_llm_response(context, user_query):
    """Simulates an LLM 'thinking' and generating a response based on context."""
    print("\n[LLM Thinking...]")
    time.sleep(1)
    
    if "No specific" in context:
        return f"I'm sorry, I couldn't find info on that. However, I can help with vacation, remote work, or benefits!"
    
    return f"Based on the handbook: {context} Is there anything else about that you'd like to know?"

# --- MAIN RAG FLOW ---
print("--- 🤖 Welcome to the GloboCorp AI Assistant 🤖 ---")
user_input = input("How can I help you today? (Try asking about vacation or remote work): ")

# Step 1: Retrieval
context = mock_embedding_search(user_input)

# Step 2: Generation
response = mock_llm_response(context, user_input)

print(f"\nAI: {response}")
print("\n🎉 Week 4 Milestone Complete! You've built a full RAG system flow.")
