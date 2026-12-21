import os
from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Gaurav AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: #0b1120;
    color: #f1f5f9;
}

/* Main Container */
.block-container {
    max-width: 950px;
    padding-top: 2rem;
    padding-bottom: 6rem;
}

/* Hide default header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263449;
}

/* Sidebar heading */
[data-testid="stSidebar"] h2 {
    color: #818cf8 !important;
}

/* Main title */
.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: 750;
    color: #a5b4fc;
    letter-spacing: -1px;
    margin-bottom: 8px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 15px;
    margin-bottom: 35px;
}

/* Welcome Card */
.welcome-card {
    background: linear-gradient(135deg, #172554, #312e81);
    border: 1px solid #4f46e5;
    border-radius: 18px;
    padding: 28px;
    margin-top: 20px;
    margin-bottom: 30px;
    box-shadow: 0 8px 30px rgba(49, 46, 129, 0.15);
}

.welcome-card h3 {
    color: #ffffff !important;
    font-size: 23px;
}

.welcome-card p {
    color: #cbd5e1;
    font-size: 15px;
    line-height: 1.8;
}

/* Chat Messages */
[data-testid="stChatMessage"] {
    background: #172033;
    border: 1px solid #29374d;
    border-radius: 15px;
    padding: 16px;
    margin-bottom: 14px;
}

/* Chat Input Outer Container */
[data-testid="stChatInput"] {
    background: transparent !important;
    border: none !important;
}

/* Professional Input Box */
[data-testid="stChatInput"] > div {
    background: #1e293b !important;
    border: 1px solid #475569 !important;
    border-radius: 18px !important;
    box-shadow: 0 5px 25px rgba(0,0,0,0.25);
    padding: 8px 12px !important;
    transition: all 0.3s ease;
}

/* Input Focus */
[data-testid="stChatInput"] > div:focus-within {
    border: 1px solid #818cf8 !important;
    box-shadow: 0 0 0 3px rgba(99,102,241,0.15);
}

/* Input Textarea */
[data-testid="stChatInput"] textarea {
    color: #f8fafc !important;
    background: transparent !important;
    font-size: 15px !important;
    caret-color: #818cf8;
}

/* Placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #94a3b8 !important;
}

/* Send Button */
[data-testid="stChatInput"] button {
    background: #6366f1 !important;
    border-radius: 12px !important;
    border: none !important;
    color: white !important;
    transition: 0.3s ease;
}

[data-testid="stChatInput"] button:hover {
    background: #818cf8 !important;
}

/* Sidebar Buttons */
.stButton button {
    background: #1e293b;
    color: #e2e8f0;
    border: 1px solid #334155;
    border-radius: 10px;
}

.stButton button:hover {
    border-color: #818cf8;
    color: #a5b4fc;
}

/* Suggestion Cards */
div[data-testid="stAlert"] {
    background: #172033;
    border: 1px solid #334155;
    border-radius: 12px;
}

/* Divider */
hr {
    border-color: #263449;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    padding: 25px 0;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("## 🤖 Gaurav AI")

    st.caption("Your Personal AI Assistant")

    st.divider()

    st.markdown("### ⚙️ AI Configuration")

    st.info("Model: GPT OSS 120B")

    st.caption("Powered by Groq")

    st.divider()

    st.markdown("### 👨‍💻 Developer")

    st.markdown("**Gaurav Katre**")

    st.caption("Data Science | AI/ML Enthusiast")

    st.divider()

    st.markdown("### 🔗 Connect")

    st.markdown(
        "[GitHub](https://github.com/gauravkatre55)"
    )

    st.markdown(
        "[LinkedIn](https://www.linkedin.com/in/gauravkatre/)"
    )

    st.divider()

    st.caption("Built with ❤️ using Streamlit & Groq")


# ---------------- SESSION STATE ----------------

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []


# ---------------- MAIN HEADER ----------------

st.markdown("""
<div class="main-title">
    ✨ Gaurav AI Assistant
</div>

<div class="subtitle">
    Your intelligent companion for learning, coding and exploring ideas.
</div>
""", unsafe_allow_html=True)


# ---------------- WELCOME SECTION ----------------

if not st.session_state.chat_history:

    st.markdown("""
    <div class="welcome-card">
        <h3>👋 Welcome to Gaurav AI!</h3>
        <p>
        I'm your personal AI assistant. Ask me anything about
        Python, Data Science, Machine Learning, SQL and Artificial Intelligence.
        </p>
        <p>
        💡 Let's learn, explore and build something amazing together!
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 💡 Explore Topics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("🐍 Python Programming")

    with col2:
        st.info("🤖 Machine Learning")

    with col3:
        st.info("📊 Data Science")


# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.chat_history:

    with st.chat_message(message['role']):

        st.markdown(message['content'])


# ---------------- API CONFIGURATION ----------------

# ---------------- API CONFIGURATION ----------------

api_key = os.getenv("GROQ_API_KEY")

# Check Streamlit Cloud Secrets if environment variable is unavailable
if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        api_key = None

if not api_key:
    st.error("Groq API key not found. Please configure your API key.")
    st.stop()

if not api_key:
    st.error("Groq API key not found. Please configure your API key.")
    st.stop()


# ---------------- INITIALIZE CHATGROQ ----------------

LLM = ChatGroq(
    model='openai/gpt-oss-120b',
    temperature=0.2,
    groq_api_key=api_key
)


# ---------------- CHAT INPUT ----------------

user_prompt = st.chat_input("Message Gaurav AI...")

if user_prompt:

    # Display user message
    with st.chat_message('user'):

        st.markdown(user_prompt)

    # Append user input
    st.session_state.chat_history.append({
        'role': 'user',
        'content': user_prompt
    })

    # Generate response
    with st.chat_message('assistant'):

        with st.spinner("Gaurav AI is thinking..."):

            try:

                response = LLM.invoke(
                    input=[
                        {
                            'role': 'system',
                            'content': 'You are a helpful assistant.'
                        },
                        *st.session_state.chat_history
                    ]
                )

                assistant_response = response.content

                st.markdown(assistant_response)

                st.session_state.chat_history.append({
                    'role': 'assistant',
                    'content': assistant_response
                })

            except Exception as e:

                st.error(f"Something went wrong: {e}")


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    Built with ❤️ by Gaurav Katre |
    Powered by Streamlit & Groq
</div>
""", unsafe_allow_html=True)