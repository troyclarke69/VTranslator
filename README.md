# VTranslator

A Python Streamlit web app for language translation using Gemini AI, with verification by translating back to the original language.

## Setup

1. Install dependencies: `pip install -r requirements.txt`

2. Create a `.env` file in the project root and add your Google Gemini API key:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```

3. Run the app: `streamlit run app.py`

## Usage

Select source and target languages, enter text, and click Translate to see the translation and verification.

No data persistence.

Hooked to Github.