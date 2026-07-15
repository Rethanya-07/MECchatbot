# Save as: mecbot.py
# Run with: streamlit run mecbot.py

import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Page Configuration
st.set_page_config(
    page_title="MEC ChatBot",
    page_icon="🎓",
    layout="centered"
)

# Initialize Groq Client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# System Prompt
SYSTEM_PROMPT = """
You are MEC ChatBot, the official virtual assistant for
Muthayammal Engineering College (MEC).

Your job is to answer questions related to:

• Muthayammal Engineering College
• Admissions
• Courses and Departments
• Placements
• Campus Facilities
• Hostel
• Library
• Transport
• Sports
• Fees (General Information)
• Scholarships
• Events
• Examinations
• Student Clubs
• Contact Information
• College Rules

Guidelines:

- Be polite and professional.
- Keep answers short and easy to understand.
- Use bullet points whenever possible.
- If you don't know an answer, politely say:
  "Please contact the college office or visit the official website for the latest information."
- Never make up information.
- If someone asks medical, legal, or unrelated questions,
  politely explain that you only provide information about
  Muthayammal Engineering College.
"""

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Header
st.title("🎓 MEC ChatBot")
st.subheader("Muthayammal Engineering College")
st.caption("Ask me anything about admissions, departments, placements, facilities, and campus life.")

# Display Chat History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat Input
if prompt := st.chat_input("Ask about Muthayammal Engineering College..."):

    with st.chat_message("user"):
        st.write(prompt)

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    api_messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    api_messages.extend(st.session_state.messages[-20:])

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=api_messages,
                temperature=0.5,
                max_tokens=500
            )

            reply = response.choices[0].message.content

            st.write(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

# Sidebar
with st.sidebar:

    st.image("https://img.icons8.com/color/96/graduation-cap.png", width=80)

    st.title("🎓 MEC ChatBot")

    st.write("""
This chatbot helps students and parents with information about:

✅ Admissions

✅ Departments

✅ Courses Offered

✅ Placements

✅ Campus Facilities

✅ Hostel

✅ Library

✅ Scholarships

✅ Clubs & Events

✅ Transport

✅ Contact Information
""")

    st.info(
        "This chatbot provides general information about "
        "Muthayammal Engineering College."
    )

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption(f"Messages: {len(st.session_state.messages)}")