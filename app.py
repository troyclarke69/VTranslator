import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key from environment
api_key = os.getenv('GOOGLE_API_KEY')
if not api_key:
    st.error("Please set the GOOGLE_API_KEY environment variable with your Gemini API key.")
    st.stop()

# Configure Gemini
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-3.1-pro-preview')

# App title
st.title("AI Language Translator with Verification")

# Language options (common ones)
languages = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Chinese (Mandarin)": "zh",
    "Japanese": "ja",
    "Korean": "ko",
    "Russian": "ru",
    "Arabic": "ar",
    "Hindi": "hi"
}

# Select source and target languages
col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("Source Language", list(languages.keys()))
with col2:
    target_lang = st.selectbox("Target Language", list(languages.keys()))

# Text input
text = st.text_area("Enter text to translate", height=100)

# Translate button
if st.button("Translate"):
    if text.strip():
        # Forward translation
        prompt_forward = f"Translate the following text from {source_lang} to {target_lang}. Provide only the translation, no additional text: {text}"
        response_forward = model.generate_content(prompt_forward)
        translation = response_forward.text.strip()

        st.subheader(f"Translation to {target_lang}")
        st.write(translation)

        # Reverse translation for verification
        prompt_reverse = f"Translate the following text from {target_lang} to {source_lang}. Provide only the translation, no additional text: {translation}"
        response_reverse = model.generate_content(prompt_reverse)
        verification = response_reverse.text.strip()

        st.subheader(f"Verification (Translated back to {source_lang})")
        st.write(verification)

        # Show original for comparison
        st.subheader("Comparison")
        st.write(f"**Original ({source_lang}):** {text}")
        st.write(f"**Verification ({source_lang}):** {verification}")
    else:
        st.error("Please enter some text to translate.")