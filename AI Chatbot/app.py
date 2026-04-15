import streamlit as st
from dotenv import load_dotenv
from utils.pdf_handler import extract_text_from_pdf
from utils.vector_store import create_vector_store, search
from utils.llm_handler import get_pdf_response

from components.chat_ui import render_chat_interface
from utils.llm_handler import get_ai_response
from utils.memory import ChatMemory

load_dotenv()

st.set_page_config(page_title="AI Chatbot LLM", layout="wide")
st.markdown("""
    <style>
        body {
            background-color: #0E1117;
            color: white;
        }
    </style>
""", unsafe_allow_html=True)

# Initialize session memory
if "history" not in st.session_state:
    st.session_state.history = []

memory = ChatMemory(st.session_state.history)

# Sidebar
st.sidebar.title("⚙️ Controls")

if st.sidebar.button("🧹 Clear Chat"):
    memory.clear()
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("### ℹ️ About")
st.sidebar.info("This AI chatbot is powered by Groq LLM and built using Streamlit.")
uploaded_file = st.sidebar.file_uploader("📄 Upload PDF", type="pdf")

if uploaded_file:
    text = extract_text_from_pdf(uploaded_file)

    index, sentences = create_vector_store(text)

    st.session_state.index = index
    st.session_state.sentences = sentences

    st.sidebar.success("PDF processed!")

# Chat UI
user_message = render_chat_interface(memory)

# Chat logic
if user_message:
    memory.add_user_message(user_message)

    # If PDF uploaded → use PDF chatbot
    if "index" in st.session_state:
        context = search(user_message, st.session_state.index, st.session_state.sentences)
        response = get_pdf_response(user_message, context)
    else:
        response = get_ai_response(memory.get_history())

    memory.add_assistant_message(response)

    st.rerun()