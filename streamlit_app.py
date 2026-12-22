
import streamlit as st
from chatbot.ai_engine import get_bot_response

# Page settings
st.set_page_config(
    page_title="AI Healthcare Bot",
    page_icon="🏥"
)

# Application title
st.title("🏥 AI Healthcare Bot")
st.subheader("Your Personal Healthcare Information Assistant")

st.write("Ask me your healthcare questions!")

# Store chat messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Accept user question
user_message = st.chat_input("Enter your healthcare question...")

if user_message:
    st.session_state.messages.append({
        "role": "user",
        "content": user_message
    })

    response = get_bot_response(user_message)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()

# Medical disclaimer
st.warning(
    "This chatbot provides general health information only. "
    "It does not provide medical diagnosis or treatment. "
    "For emergencies, contact local emergency services."
)
