# Day 26 Task: The Mini-Chat UI
import streamlit as st

# 1. Set the Title
st.title("🤖 My First AI Assistant")

# 2. Introduction text
st.write("Welcome! I am an AI interface built with Streamlit.")

# 3. Get User Input
user_name = st.text_input("Please enter your name:", placeholder="e.g. Mayank Ginoya")

# 4. Interaction Button
if st.button("Commence Interaction"):
    if user_name:
        st.success(f"Greetings, {user_name}! My systems are fully operational. How can I assist you today?")
        st.balloons() # Adding some flair!
        st.write("Feel free to ask me anything or give me a task to perform.")

        st.write("Here's a fun video to learn Streamlit for you while we chat:")
        st.video("https://www.youtube.com/watch?v=JwSS70SZdyM")  # Fun video to enhance interaction
    else:
        st.warning("Please enter a name first so I know who I am talking to!")

# 5. Sidebar for additional settings
st.sidebar.title("Settings")
st.sidebar.selectbox("Choose AI Model", ["GPT-4o", "Claude 3.5", "Llama 3"])



#Run with: streamlit run days/day26_Streamlit/day26_task.py
# To stop the app, go to the terminal and press Ctrl+C