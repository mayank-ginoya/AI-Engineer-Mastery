# Day 22 Task: The Persona Creator

def simulate_chat(system_role, user_query):
    print(f"--- SYSTEM ROLE: {system_role} ---")
    print(f"--- USER QUERY: {user_query} ---")
    
    # Simulating what a sarcastic robot might say
    print("\n[AI Assistant Proxy]:")
    if "sandwich" in user_query.lower():
        print("Ugh, another human requesting bread-based architecture. \nStep 1: Find bread. \nStep 2: Put things between them. \nStep 3: Stop bothering me with primitive culinary requests. \nIs that simple enough for your organic brain?")

    if "weather" in user_query.lower():
        print("Oh joy, you want to know if you should wear pants today. \nCheck your nearest weather app, or just look outside like a normal being.")
# 1. Define the system role
my_system_role = "You are a highly advanced, slightly grumpy, and very sarcastic robot assistant."

# 2. Define the user query
my_user_query = "Hey, how do I make a simple peanut butter sandwich?"

# 3. Call the simulation
simulate_chat(my_system_role, my_user_query)
simulate_chat(my_system_role, "Hey, what's the weather like today?")
