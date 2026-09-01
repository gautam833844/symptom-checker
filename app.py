import streamlit as st
from agent import run_agent


def render_response(response):
    """Render either a dict payload or a plain string response."""
    if isinstance(response, dict):
        st.json(response)
    else:
        st.markdown(str(response))


# Configure the Streamlit page
st.set_page_config(page_title="AI Symptom Checker",
                   page_icon="🩺", layout="centered")

# Display warning banner
st.error("⚠️ This tool is for informational purposes only. It is NOT a substitute for professional medical advice. Always consult a qualified doctor.")

# Display main title
st.title("🩺 AI Symptom Checker")

# Configure sidebar with instructions
st.sidebar.title("ℹ️ How to use")
st.sidebar.markdown("""
1. Type your symptoms separated by commas
2. Example: fever, cough, fatigue
3. The AI will identify possible conditions and severity level
4. Always follow up with a real doctor
""")
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Initialize session state for chat messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display all past messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if isinstance(msg.get("content"), dict):
            st.json(msg["content"])
        else:
            st.markdown(str(msg["content"]))

# Get user input from chat input box
user_input = st.chat_input(
    "Describe your symptoms, e.g. fever, cough, fatigue...")

# Process user input and generate response
if user_input is not None:
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Append user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Display assistant message with spinner
    with st.chat_message("assistant"):
        with st.spinner("Analyzing your symptoms..."):
            response = run_agent(user_input, st.session_state.messages)
        render_response(response)

    # Append assistant message to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})
