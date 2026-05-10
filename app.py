import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
import time
from datetime import datetime

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="ChemMentor AI",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# LOAD ENV
# =========================
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# =========================
# GROQ CONFIG
# =========================
MODEL_ID = "llama-3.3-70b-versatile"
MODEL_NAME = "Llama 3.3 70B"
client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None

# =========================
# SESSION STATE
# =========================
if "messages" not in st.session_state:
    st.session_state.messages = []

if "total_questions" not in st.session_state:
    st.session_state.total_questions = 0

# =========================
# SIDEBAR
# =========================
with st.sidebar:

    st.title(" AI Configuration")

    theme_mode = st.radio(
        "Mode Tampilan",
        ["Gelap", "Terang"],
        horizontal=True
    )

    st.divider()

    ai_personality = st.selectbox(
        "AI Personality",
        [
            "Friendly Tutor",
            "Professional Lecturer",
            "Scientific Researcher",
            "Motivational Mentor",
            "Strict Assistant"
        ]
    )

    domain = st.selectbox(
        "Knowledge Domain",
        [
            "General Chemistry",
            "Organic Chemistry",
            "Physical Chemistry",
            "Chemical Engineering",
            "Laboratory Safety",
            "Thermodynamics",
            "Education Assistant",
            "Productivity Assistant"
        ]
    )

    response_style = st.selectbox(
        "Response Style",
        [
            "Simple",
            "Detailed",
            "Step-by-Step",
            "Academic",
            "Concise"
        ]
    )

    creativity = st.slider(
        "Creativity Level",
        0.0,
        1.0,
        0.7
    )

    st.divider()

    st.subheader(" Features")

    use_memory = st.toggle("Conversation Memory", value=True)
    typing_effect = st.toggle("Typing Animation", value=True)

    st.divider()

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.session_state.total_questions = 0
        st.rerun()

    st.divider()

    st.markdown("### Statistics")

    st.metric(
        "Total Questions",
        st.session_state.total_questions
    )

    st.metric(
        "Conversation Length",
        len(st.session_state.messages)
    )

    st.divider()

    st.markdown("### About")
    st.write(
        "ChemMentor AI adalah chatbot berbasis Groq AI yang dibuat menggunakan Streamlit untuk Final Project AI."
    )

# =========================
# CUSTOM CSS
# =========================
themes = {
    "Gelap": {
        "app_bg": "linear-gradient(135deg, #08111f 0%, #0f172a 48%, #182033 100%)",
        "sidebar_bg": "#0b1120",
        "card_bg": "#1f2937",
        "card_border": "#475569",
        "primary_text": "#f8fafc",
        "secondary_text": "#cbd5e1",
        "input_bg": "#111827",
        "user_bg": "#2563eb",
        "user_text": "#ffffff",
        "bot_bg": "#111827",
        "bot_text": "#f8fafc",
        "bot_link": "#93c5fd",
        "code_bg": "#020617",
        "glow": "#3b82f6",
        "button_bg": "#2563eb",
        "button_text": "#ffffff"
    },
    "Terang": {
        "app_bg": "linear-gradient(to bottom right, #f8fafc, #e0f2fe)",
        "sidebar_bg": "#ffffff",
        "card_bg": "#ffffff",
        "card_border": "#cbd5e1",
        "primary_text": "#0f172a",
        "secondary_text": "#475569",
        "input_bg": "#ffffff",
        "user_bg": "#1d4ed8",
        "user_text": "#ffffff",
        "bot_bg": "#0f172a",
        "bot_text": "#f8fafc",
        "bot_link": "#bfdbfe",
        "code_bg": "#1e293b",
        "glow": "#2563eb",
        "button_bg": "#1d4ed8",
        "button_text": "#ffffff"
    }
}

active_theme = themes[theme_mode]

st.markdown(f"""
<style>

.main,
.stApp,
html,
body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
.block-container {{
    background: {active_theme["app_bg"]} !important;
    color: {active_theme["primary_text"]} !important;
}}

[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] {{
    background: transparent !important;
    color: {active_theme["primary_text"]} !important;
}}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5,
.stApp h6,
.stApp p,
.stApp label,
.stApp span,
.stApp div {{
    color: {active_theme["primary_text"]};
}}

[data-testid="stSidebar"] {{
    background-color: {active_theme["sidebar_bg"]};
}}

[data-testid="stSidebar"] * {{
    color: {active_theme["primary_text"]} !important;
}}

[data-testid="stSidebar"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] input {{
    background-color: {active_theme["input_bg"]} !important;
    border-color: {active_theme["card_border"]} !important;
    color: {active_theme["primary_text"]} !important;
}}

[data-testid="stSidebar"] [data-baseweb="select"] span,
[data-testid="stSidebar"] [data-baseweb="select"] svg {{
    color: {active_theme["primary_text"]} !important;
    fill: {active_theme["primary_text"]} !important;
}}

[data-baseweb="popover"],
[data-baseweb="menu"],
[role="listbox"] {{
    background-color: {active_theme["card_bg"]} !important;
    color: {active_theme["primary_text"]} !important;
}}

[role="option"] {{
    background-color: {active_theme["card_bg"]} !important;
    color: {active_theme["primary_text"]} !important;
}}

[role="option"]:hover {{
    background-color: {active_theme["input_bg"]} !important;
}}

.chat-user {{
    background: {active_theme["user_bg"]};
    color: {active_theme["user_text"]} !important;
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 10px;
}}

.chat-user * {{
    color: {active_theme["user_text"]} !important;
}}

.chat-bot {{
    background: {active_theme["bot_bg"]};
    color: {active_theme["bot_text"]} !important;
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 10px;
    border: 1px solid {active_theme["card_border"]};
    line-height: 1.6;
}}

.chat-bot,
.chat-bot * {{
    color: {active_theme["bot_text"]} !important;
}}

.chat-bot a {{
    color: {active_theme["bot_link"]} !important;
}}

.chat-bot code,
.chat-bot pre {{
    background-color: {active_theme["code_bg"]} !important;
    color: {active_theme["bot_text"]} !important;
    border-radius: 6px;
}}

[data-testid="stBottomBlockContainer"],
.stChatFloatingInputContainer {{
    background: {active_theme["app_bg"]} !important;
}}

[data-testid="stBottomBlockContainer"] > div,
.stChatFloatingInputContainer > div {{
    background: transparent !important;
}}

[data-testid="stChatInput"] {{
    background-color: {active_theme["card_bg"]} !important;
    border: 1px solid {active_theme["card_border"]} !important;
    border-radius: 12px !important;
    padding: 8px 12px !important;
}}

[data-testid="stChatInput"] > div {{
    background: transparent !important;
}}

.stChatInput input,
.stChatInput textarea,
[data-testid="stChatInput"] textarea {{
    background-color: {active_theme["input_bg"]} !important;
    color: {active_theme["primary_text"]} !important;
    border: 1px solid {active_theme["card_border"]} !important;
}}

[data-testid="stChatInput"] textarea::placeholder {{
    color: {active_theme["secondary_text"]} !important;
}}

.metric-card {{
    background: {active_theme["card_bg"]};
    color: {active_theme["primary_text"]};
    padding: 20px;
    border-radius: 20px;
    text-align: center;
    border: 1px solid {active_theme["card_border"]};
    min-height: 145px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 16px;
}}

.metric-card * {{
    color: {active_theme["primary_text"]} !important;
    text-align: center !important;
    width: 100%;
}}

.metric-card h3,
.metric-card p {{
    margin: 0 !important;
}}

.metric-card h3 {{
    font-size: 28px;
    line-height: 1.2;
}}

.metric-card p {{
    font-size: 16px;
    line-height: 1.4;
}}

.glow {{
    font-size: 50px;
    font-weight: bold;
    color: {active_theme["primary_text"]};
    text-align: center;
    text-shadow: 0 0 10px {active_theme["glow"]},
                 0 0 20px {active_theme["glow"]},
                 0 0 40px {active_theme["glow"]};
}}

.small-text {{
    color: {active_theme["secondary_text"]} !important;
    text-align: center;
    margin-bottom: 30px;
}}

.stButton button,
.stDownloadButton button {{
    background-color: {active_theme["button_bg"]};
    color: {active_theme["button_text"]} !important;
    border: 1px solid {active_theme["button_bg"]};
}}

hr {{
    border-color: {active_theme["card_border"]};
}}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.markdown(
    "<div class='glow'>🧪 ChemMentor AI</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='small-text'>Advanced AI Assistant powered by Groq + Streamlit</div>",
    unsafe_allow_html=True
)

# =========================
# TOP CARDS
# =========================
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        f"""
        <div class='metric-card'>
        <h3>Model</h3>
        <p>{MODEL_NAME}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class='metric-card'>
        <h3>Domain</h3>
        <p>{domain}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"""
        <div class='metric-card'>
        <h3>Personality</h3>
        <p>{ai_personality}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.write("")
st.write("")

# =========================
# DISPLAY CHAT
# =========================
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message["role"] == "user":
            st.markdown(
                f"<div class='chat-user'>{message['content']}</div>",
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"<div class='chat-bot'>{message['content']}</div>",
                unsafe_allow_html=True
            )

# =========================
# CHAT INPUT
# =========================
prompt = st.chat_input("Ask anything...")

# =========================
# USER MESSAGE
# =========================
if prompt:

    current_time = datetime.now().strftime("%H:%M")

    st.session_state.total_questions += 1

    st.session_state.messages.append(
        {
            "role": "user",
            "content": f" {current_time}\n\n{prompt}"
        }
    )

    with st.chat_message("user"):
        st.markdown(
            f"<div class='chat-user'> {current_time}<br><br>{prompt}</div>",
            unsafe_allow_html=True
        )

    # =========================
    # AI RESPONSE
    # =========================
    with st.chat_message("assistant"):

        with st.spinner("AI is thinking..."):

            # Memory
            conversation_history = ""

            if use_memory:
                for msg in st.session_state.messages[-6:]:
                    conversation_history += f"{msg['role']}: {msg['content']}\n"

            system_prompt = f"""
            You are ChemMentor AI.

            Personality:
            {ai_personality}

            Knowledge Domain:
            {domain}

            Response Style:
            {response_style}

            Rules:
            - Answer clearly
            - Use structured explanation
            - Give educational insights
            - Be interactive
            - Use markdown formatting
            - If relevant, provide bullet points
            - If relevant, provide examples
            - Do not hallucinate fake facts
            - If unsure, say you are unsure

            Conversation History:
            {conversation_history}
            """

            if client is None:
                ai_response = (
                    "GROQ_API_KEY belum ditemukan. "
                    "Tambahkan GROQ_API_KEY ke file .env, lalu restart aplikasi."
                )
            else:
                try:
                    response = client.chat.completions.create(
                        model=MODEL_ID,
                        messages=[
                            {
                                "role": "system",
                                "content": system_prompt
                            },
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        temperature=creativity,
                        max_tokens=2048,
                        top_p=0.95
                    )

                    ai_response = response.choices[0].message.content

                except Exception as error:
                    ai_response = f"Maaf, terjadi error saat menghubungi AI: {error}"

        # Typing Animation
        if typing_effect:

            message_placeholder = st.empty()
            full_response = ""

            for chunk in ai_response.split():
                full_response += chunk + " "
                time.sleep(0.02)

                message_placeholder.markdown(
                    f"<div class='chat-bot'>{full_response}</div>",
                    unsafe_allow_html=True
                )

        else:
            st.markdown(
                f"<div class='chat-bot'>{ai_response}</div>",
                unsafe_allow_html=True
            )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": ai_response
        }
    )

# =========================
# EXPORT CHAT
# =========================
if len(st.session_state.messages) > 0:

    export_text = ""

    for msg in st.session_state.messages:
        export_text += f"{msg['role'].upper()}:\n{msg['content']}\n\n"

    st.download_button(
        label="Download Conversation",
        data=export_text,
        file_name="conversation.txt",
        mime="text/plain"
    )

# =========================
# FOOTER
# =========================
st.write("")
st.write("")
st.divider()

st.markdown(
    """
    <center>
    <p style='color: gray;'>
    Built with using Streamlit + Groq AI
    </p>
    </center>
    """,
    unsafe_allow_html=True
)
