import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# App title
st.set_page_config(page_title="Prompt Engineering Assistant", layout="centered")
st.title("🚀 Prompt Engineering Assistant (AI Powered)")

# User input
user_input = st.text_input("Enter your task:")

# Dropdowns
role = st.selectbox(
    "Select Role",
    ["Expert Assistant", "Teacher", "Resume Builder", "Software Engineer"]
)

format_type = st.selectbox(
    "Select Format",
    ["Bullet Points", "Step-by-step", "Paragraph", "Structured"]
)

tone = st.selectbox(
    "Select Tone",
    ["Simple", "Professional", "Detailed"]
)

# Store history
if "history" not in st.session_state:
    st.session_state.history = []

# Button click
if st.button("Generate Smart Prompt"):
    if user_input:
        prompt = f"""
Convert this into a structured prompt:

Role: {role}
Task: {user_input}
Format: {format_type}
Tone: {tone}

Also add constraints like:
- clarity
- examples
- conciseness
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a prompt engineering expert."},
                {"role": "user", "content": prompt}
            ]
        )

        result = response.choices[0].message.content

        # Save to history
        st.session_state.history.append(result)

        # Display output
        st.subheader("✅ AI Generated Prompt:")
        st.code(result)

        # Copy button
        st.download_button(
            label="📋 Download Prompt",
            data=result,
            file_name="prompt.txt",
            mime="text/plain"
        )

    else:
        st.warning("Please enter a task")

# Show history
if st.session_state.history:
    st.subheader("🕘 Prompt History")
    for i, item in enumerate(reversed(st.session_state.history), 1):
        st.code(item)