import streamlit as st
import os
import sys


ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(ROOT_DIR, "src")
sys.path.append(SRC_DIR)

from categorize import classify_message
from sentiment import analyze_sentiment
from autoreply import generate_reply


# ---- Streamlit App ----
st.set_page_config(page_title="AI Message Processor", layout="centered")

st.title("📩 AI Message Processor ")
st.write("Analyze customer messages → categorize → sentiment → auto-reply. All offline.")


# Text input box
user_input = st.text_area("Enter a customer message:", height=150)

if st.button("Process Message"):
    if not user_input.strip():
        st.warning("Please enter a message before processing.")
    else:
        # Run pipeline on the input
        category = classify_message(user_input)
        sentiment = analyze_sentiment(user_input)
        reply = generate_reply(user_input, category, sentiment)

        # Display results
        st.subheader("🔍 Analysis Results")
        st.write(f"**Category:** {category}")
        st.write(f"**Sentiment:** {sentiment}")

        st.subheader("✉️ Suggested Auto Reply")
        st.info(reply)


st.markdown("---")
st.write(" 100% offline NLP engine.")
