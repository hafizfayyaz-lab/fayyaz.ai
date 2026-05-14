import streamlit as st
from groq import Groq
import os
from datetime import datetime

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Fayyaz AI",
    page_icon="🤖",
    layout="wide"
)

# =========================
# API KEY SETUP (Line 18)
# =========================
# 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:
api_key = "import streamlit as st
from groq import Groq
import os
from datetime import datetime

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Fayyaz AI",
    page_icon="🤖",
    layout="wide"
)

# =========================
# API KEY SETUP (Line 18)
# =========================
# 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:
api_key = "Sohail" 

if api_key == "Sohail":
    st.warning("Please replace 'Sohail' with your actual Groq API Key.")
    st.stop()

client = Groq(api_key=api_key)

# =========================
# STYLISH UI (CUSTOM CSS)
# =========================
st.markdown("""
<style>
    .custom-title {text-align:center; font-size:45px; font-weight:700; color:#4A90E2;}
    .custom-subtitle {text-align:center; color:gray; margin-bottom:20px;}
    .stChatMessage {border-radius: 15px;}
</style>
""", unsafe_allow_html=True)

st.markdown("<p class='custom-title'>🤖 Fayyaz AI</p>", unsafe_allow_html=True)
st.markdown("<p class='custom-subtitle'>Powered by Groq + Llama 3.1</p>", unsafe_allow_html=True)

# =========================
# SIDEBAR SETTINGS
# =========================
with st.sidebar:
    st.title("⚙️ Settings")
    model = st.selectbox("Choose Model", ["llama-3.1-8b-instant", "llama3-70b-8192"])
    temp = st.slider("Creativity (Temperature)", 0.0, 1.0, 0.7)
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# =========================
# CHAT LOGIC
# =========================
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User Input
if prompt := st.chat_input("Ask Fayyaz AI anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # AI Response
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_res = ""
        
        try:
            stream = client.chat.completions.create(
                model=model,
                messages=[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
                temperature=temp,
                stream=True
            )
            for chunk in stream:
                content = chunk.choices[0].delta.content
                if content:
                    full_res += content
                    response_placeholder.markdown(full_res + "▌")
            response_placeholder.markdown(full_res)
        except Exception as e:
            st.error(f"Error: {e}")
            
    st.session_state.messages.append({"role": "assistant", "content": full_res})" 

if api_key == "Sohail":
    st.warning("Please replace 'Sohail' with your actual Groq API Key.")
    st.stop()

client = Groq(api_key=api_key)

# =========================
# STYLISH UI (CUSTOM CSS)
# =========================
st.markdown("""
<style>
    .custom-title {text-align:center; font-size:45px; font-weight:700; color:#4A90E2;}
    .custom-subtitle {text-align:center; color:gray; margin-bottom:20px;}
    .stChatMessage {border-radius: 15px;}
</style>
""", unsafe_allow_html=True)

st.markdown("<p class='custom-title'>🤖 Fayyaz AI</p>", unsafe_allow_html=True)
st.markdown("<p class='custom-subtitle'>Powered by Groq + Llama 3.1</p>", unsafe_allow_html=True)

# =========================
# SIDEBAR SETTINGS
# =========================
with st.sidebar:
    st.title("⚙️ Settings")
    model = st.selectbox("Choose Model", ["llama-3.1-8b-instant", "llama3-70b-8192"])
    temp = st.slider("Creativity (Temperature)", 0.0, 1.0, 0.7)
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# =========================
# CHAT LOGIC
# =========================
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User Input
if prompt := st.chat_input("Ask Fayyaz AI anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # AI Response
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_res = ""
        
        try:
            stream = client.chat.completions.create(
                model=model,
                messages=[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
                temperature=temp,
                stream=True
            )
            for chunk in stream:
                content = chunk.choices[0].delta.content
                if content:
                    full_res += content
                    response_placeholder.markdown(full_res + "▌")
            response_placeholder.markdown(full_res)
        except Exception as e:
            st.error(f"Error: {e}")
            
    st.session_state.messages.append({"role": "assistant", "content": full_res})
