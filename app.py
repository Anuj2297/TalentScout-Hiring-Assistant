import streamlit as st
import openai
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# ---------- PROMPT ENGINEERING ----------
SYSTEM_PROMPT = """
You are TalentScout Hiring Assistant.
Your task:
1. Greet the candidate.
2. Collect details one by one:
   - Full Name
   - Email
   - Phone Number
   - Years of Experience
   - Desired Position
   - Current Location
   - Tech Stack
3. After tech stack, ask 3–5 technical questions.
4. Stay professional.
5. End conversation on bye / exit / quit.
"""

# ---------- FALLBACK (NO API / QUOTA SAFE) ----------
def fallback_response(user_input):
    text = user_input.lower()

    if "python" in text:
        return (
            "Here are some Python interview questions:\n"
            "1. What is the difference between list and tuple?\n"
            "2. Explain decorators in Python.\n"
            "3. How does Python handle memory management?"
        )
    elif "sql" in text:
        return (
            "Here are some SQL interview questions:\n"
            "1. Difference between WHERE and HAVING?\n"
            "2. Explain JOIN types.\n"
            "3. What are indexes?"
        )
    elif "power bi" in text:
        return (
            "Here are some Power BI questions:\n"
            "1. What is DAX?\n"
            "2. Difference between calculated column and measure?\n"
            "3. What are slicers?"
        )
    else:
        return "Thank you. Please continue."

# ---------- STREAMLIT UI ----------
st.set_page_config(page_title="TalentScout Hiring Assistant")
st.title("🤖 TalentScout Hiring Assistant")
st.write("Initial candidate screening chatbot")

# Initialize session
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    st.session_state.started = False

# Display chat history
for msg in st.session_state.messages:
    if msg["role"] != "system":
        st.chat_message(msg["role"]).write(msg["content"])

# Start conversation
if not st.session_state.started:
    greeting = "Hello! I’m the TalentScout Hiring Assistant. What is your full name?"
    st.session_state.messages.append({"role": "assistant", "content": greeting})
    st.chat_message("assistant").write(greeting)
    st.session_state.started = True

# User input
user_input = st.chat_input("Type your response here...")

if user_input:
    if user_input.lower() in ["bye", "exit", "quit"]:
        farewell = "Thank you for your time! Our recruitment team will contact you soon."
        st.chat_message("assistant").write(farewell)
        st.stop()

    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    # Try OpenAI, else fallback
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=st.session_state.messages,
            temperature=0.3
        )
        reply = response.choices[0].message["content"]
    except:
        reply = fallback_response(user_input)

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
