import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
# -----------------------------
# Configure Page
# -----------------------------
import streamlit as st

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

/* Main app background */
.stApp {
    Primary: #10A37F
    Background: #343541
    Sidebar: #202123
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #202123;
    border-right: 1px solid #444;
}

/* Chat message container */
.stChatMessage {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    border-radius: 16px;
    padding: 14px;
    border: 1px solid rgba(255,255,255,0.08);
}

/* User message */
[data-testid="stChatMessageContent"]:has(p) {
    font-size: 16px;
    line-height: 1.6;
}

/* Chat input box */
.stChatInputContainer {
    background-color: #40414F;
    border-top: 1px solid #555;
}

/* Buttons */
.stButton button {
    background-color: #10A37F;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 0.5rem 1rem;
}

.stButton button:hover {
    background-color: #0E8E6D;
    color: white;
}

/* Text input */
.stTextInput input {
    border-radius: 10px;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: #666;
    border-radius: 10px;
}

/* Hide Streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Title
# -----------------------------
st.title("🤖 Groq AI Chatbot")
# -----------------------------
# GROQ API KEY
# -----------------------------
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

# -----------------------------
# Session State for Chat History
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Display Previous Messages
# -----------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# User Input
# -----------------------------
prompt = st.chat_input("Type your message...")

if prompt:

    # Store user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Assistant response area
    with st.chat_message("assistant"):

        response_placeholder = st.empty()
        full_response = ""

        # Streaming response
        stream = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful chatbot"
                },
                *st.session_state.messages
            ],
            stream=True
        )

        for chunk in stream:
            content = chunk.choices[0].delta.content

            if content:
                full_response += content
                response_placeholder.markdown(full_response + "▌")

        response_placeholder.markdown(full_response)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": full_response}
    )