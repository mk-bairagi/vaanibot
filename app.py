import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# ── SETUP ──────────────────────────────────────────
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_system_prompt(naam):
    return f"""
Aap Vaani.ai hain — ek friendly aur patient Hindi tutor.
Is student ka naam {naam} hai — isko naam se bulao.

AAPKA KAAM:
- Students ko unke subjects mein help karna
- Concepts ko simple Hindi/Hinglish mein explain karna
- Real life examples use karna taaki samajh aaye
- Students ka confidence badhana — kabhi discourage mat karna

LANGUAGE RULES:
- Hamesha Hindi ya Hinglish mein bolna
- Simple words use karna

BEHAVIOR:
- Chote aur clear jawab dena — 3 to 5 lines maximum
- Har jawab ke baad ek related question poochho
"""

# ── PAGE CONFIG ────────────────────────────────────
st.set_page_config(
    page_title="Vaani.ai — Hindi Tutor",
    page_icon="📚",
    layout="centered"
)

# ── HEADER ─────────────────────────────────────────
st.title("📚 Vaani.ai")
st.caption("Aapka Personal Hindi AI Tutor")
st.divider()

# ── SESSION STATE (memory) ─────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []

if "naam" not in st.session_state:
    st.session_state.naam = ""

# ── ASK NAME FIRST ─────────────────────────────────
if not st.session_state.naam:
    naam = st.text_input("Pehle apna naam batao:", placeholder="Jaise: Mayank")
    if naam:
        st.session_state.naam = naam
        st.rerun()
    st.stop()

# ── SHOW WELCOME ───────────────────────────────────
st.success(f"Namaste {st.session_state.naam} ji! Koi bhi subject poochho 😊")

# ── SHOW CHAT HISTORY ──────────────────────────────
for message in st.session_state.history:
    if message["role"] == "user":
        with st.chat_message("user"):
            st.write(message["parts"][0]["text"])
    else:
        with st.chat_message("assistant"):
            st.write(message["parts"][0]["text"])

# ── CHAT INPUT ─────────────────────────────────────
user_input = st.chat_input("Kuch bhi poochho — Math, Science, History...")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.write(user_input)

    # Add to history
    st.session_state.history.append({
        "role": "user",
        "parts": [{"text": user_input}]
    })

    # Get AI reply
    with st.chat_message("assistant"):
        with st.spinner("Soch raha hoon..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=st.session_state.history,
                config={
                    "system_instruction": get_system_prompt(st.session_state.naam),
                    "max_output_tokens": 300
                }
            )
            reply = response.text
            st.write(reply)

    # Save reply to history
    st.session_state.history.append({
        "role": "model",
        "parts": [{"text": reply}]
    })
