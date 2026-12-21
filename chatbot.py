import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Get API key from Streamlit Secrets or local .env
api_key = st.secrets.get("GROQ_API_KEY") if "GROQ_API_KEY" in st.secrets else os.getenv("GROQ_API_KEY")

# Page configuration
st.set_page_config(
    page_title="Gaurav AI | Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #0b1120;
    color: #f1f5f9;
}

/* Hide Streamlit default elements */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Main container */
.block-container {
    max-width: 950px;
    padding-top: 2rem;
    padding-bottom: 7rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263244;
}

/* Sidebar text */
[data-testid="stSidebar"] p {
    color: #cbd5e1;
}

/* Main heading */
.main-title {
    font-size: 38px;
    font-weight: 750;
    text-align: center;
    color: #f8fafc;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 15px;
    margin-bottom: 35px;
}

/* Welcome card */
.welcome-card {
    background: linear-gradient(135deg, #172554, #312e81);
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #4338ca;
    margin: 25px 0;
}

.welcome-card h3 {
    color: white;
    margin-bottom: 10px;
}

.welcome-card p {
    color: #c7d2fe;
    margin-bottom: 0;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #172033;
    border: 1px solid #263449;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Input area */
[data-testid="stChatInput"] {
    border: 1px solid #475569;
    border-radius: 15px;
}

/* Buttons */
.stButton button {
    border-radius: 10px;
    border: 1px solid #334155;
    background: #1e293b;
    color: white;
    transition: 0.3s;
}

.stButton button:hover {
    border-color: #6366f1;
    color: #a5b4fc;
}

/* Sidebar heading */
.sidebar-title {
    font-size: 24px;
    font-weight: bold;
    color: #818cf8;
    margin-bottom: 5px;
}

.sidebar-subtitle {
    font-size: 13px;
    color: #94a3b8;
}

/* Footer */
.custom-footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">🤖 Gaurav AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">Your Personal AI Assistant</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### 💬 Chat Settings")

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    st.divider()

    st.markdown("### ⚙️ AI Configuration")

    st.info("Model: GPT OSS 120B")

    st.caption("Powered by Groq")

    st.divider()

    st.markdown("### 👨‍💻 Developer")

    st.markdown("**Gaurav Katre**")

    st.caption("Data Science | AI/ML Enthusiast")

    st.markdown(
        "[GitHub](https://github.com/gauravkatre55)"
    )

    st.markdown(
        "[LinkedIn](https://www.linkedin.com/in/gauravkatre/)"
    )

    st.divider()

    st.caption("© 2026 Gaurav AI. All rights reserved.")


# ---------------- SESSION STATE ----------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ---------------- MAIN HEADER ----------------

st.markdown(
    '<div class="main-title">👋 Gaurav AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask questions, explore ideas, and learn something new.</div>',
    unsafe_allow_html=True
)


# ---------------- WELCOME CARD ----------------

if not st.session_state.chat_history:

    st.markdown("""
    <div class="welcome-card">
        <h3>✨ Welcome to Gaurav AI!</h3>
        <p>
        I am your personal AI assistant. I can help you with
        Python, Data Science, Machine Learning, SQL, and much more.
        Ask me anything to get started!
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 💡 Suggested Topics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("🐍 Python Programming")

    with col2:
        st.info("🤖 Machine Learning")

    with col3:
        st.info("📊 Data Science")


# ---------------- INITIALIZE LLM ----------------

if not api_key:

    st.error("Groq API key not found. Please configure your API key in Secrets.")

    st.stop()

LLM = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    groq_api_key=api_key
)


# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ---------------- CHAT INPUT ----------------

user_prompt = st.chat_input("Message Gaurav AI...")

if user_prompt:

    # Display user message
    with st.chat_message("user"):

        st.markdown(user_prompt)

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_prompt
    })

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Gaurav AI is thinking..."):

            try:

                response = LLM.invoke(
                    [
                        {
                            "role": "system",
                            "content": "You are Gaurav AI, a helpful, professional and friendly AI assistant. Provide clear, accurate and easy-to-understand answers."
                        },
                        *st.session_state.chat_history
                    ]
                )

                assistant_response = response.content

                st.markdown(assistant_response)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": assistant_response
                })

            except Exception as e:

                st.error(f"Something went wrong: {str(e)}")


# ---------------- FOOTER ----------------

st.markdown("""
<div class="custom-footer">
    Built with ❤️ by Gaurav Katre | Powered by Streamlit & Groq
</div>
""", unsafe_allow_html=True)