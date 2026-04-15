import streamlit as st

def render_chat_interface(memory):
    # Header
    st.markdown("""
        <h1 style='text-align: center;'>🤖 AI Chatbot</h1>
        <p style='text-align: center; color: gray;'>Powered by Groq LLM</p>
        <hr>
    """, unsafe_allow_html=True)

    # Chat container
    chat_container = st.container()

    with chat_container:
        for msg in memory.get_history():
            if msg["role"] == "user":
                st.markdown(f"""
                    <div style='text-align: right; margin: 10px;'>
                        <div style='display: inline-block; background-color: #4CAF50; 
                        color: white; padding: 10px 15px; border-radius: 15px;'>
                            {msg["content"]}
                        </div>
                    </div>
                """, unsafe_allow_html=True)

            else:
                st.markdown(f"""
                    <div style='text-align: left; margin: 10px;'>
                        <div style='display: inline-block; background-color: #333; 
                        color: white; padding: 10px 15px; border-radius: 15px;'>
                            {msg["content"]}
                        </div>
                    </div>
                """, unsafe_allow_html=True)

    # Input box
    user_input = st.chat_input("💬 Type your message...")

    return user_input