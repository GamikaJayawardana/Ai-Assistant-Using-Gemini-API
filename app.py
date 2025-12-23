import streamlit as st
from google import genai
import time

# 1. Page Configuration
st.set_page_config(page_title="My Gemini Assistant", page_icon="🤖")
st.title("🤖 Gemini AI Assistant")

# 2. API Key Setup
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except:
    api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")

if not api_key:
    st.warning("Please enter your API Key to start.")
    st.stop()

# 3. Initialize the Client
try:
    client = genai.Client(api_key=api_key)
except Exception as e:
    st.error(f"Error connecting to Google: {e}")
    st.stop()

# 4. Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# 5. Display Chat History
for message in st.session_state.messages:
    role = "user" if message["role"] == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(message["content"])

# 6. Chat Input and Response
if prompt := st.chat_input("Type your message here..."):
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Save user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        try:
            # Prepare conversation history
            chat_history = [
                {"role": m["role"], "parts": [{"text": m["content"]}]}
                for m in st.session_state.messages[:-1]
            ]

            # --- KEY FIX IS HERE ---
            # We use 'gemini-flash-latest' which is the standard, stable free model.
            chat = client.chats.create(
                model='gemini-flash-latest',
                history=chat_history
            )

            # Send message
            response = chat.send_message(prompt)

            # Display result
            full_response = response.text
            message_placeholder.markdown(full_response)

            # Save assistant response
            st.session_state.messages.append(
                {"role": "model", "content": full_response})

        except Exception as e:
            # If we still hit a rate limit, show a friendly wait message
            if "429" in str(e):
                st.error(
                    "⏳ Too many requests! Please wait 30 seconds and try again.")
            else:
                st.error(f"An error occurred: {e}")
