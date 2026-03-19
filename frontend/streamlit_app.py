import streamlit as st
import requests

st.set_page_config(page_title="Breast Cancer Chatbot", page_icon="🎗️", layout="centered")

st.title("Welcome to Breast Cancer Chatbot")
st.write("Ask a question about breast cancer.")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Input box
user_input = st.text_input("Enter your question:")

# Send button
if st.button("Send"):
    if user_input.strip():
        try:
            response = requests.post(
                "http://127.0.0.1:8888/chatbot",
                data={"question": user_input}
            )

            if response.status_code == 200:
                bot_reply = response.json().get("response", "No response from server.")
            else:
                bot_reply = f"Error: {response.status_code}"

        except requests.exceptions.ConnectionError:
            bot_reply = "Could not connect to Flask backend. Make sure app.py is running."

        st.session_state.messages.append(("Me", user_input))
        st.session_state.messages.append(("Bot", bot_reply))

# Display chat history
for sender, message in st.session_state.messages:
    st.write(f"**{sender}:** {message}")