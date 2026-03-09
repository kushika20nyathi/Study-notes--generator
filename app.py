import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

st.title("📚 AI Study Notes Generator")
st.write("Paste any text or topic — get clear, structured study notes instantly!")

topic = st.text_input("What subject or topic is this about? (e.g. Python, Marketing)")
content = st.text_area("Paste your text, article or topic here:", height=300)
notes_style = st.selectbox("How do you want your notes?", [
    "Simple bullet points",
    "Detailed summary",
    "Flashcard style (Question & Answer)",
    "Mind map outline"
])

if st.button("Generate Study Notes ✨"):
    if not content:
        st.warning("Please paste some content first!")
    else:
        with st.spinner("Generating your study notes..."):
            prompt = f"""
            You are an expert study coach and teacher.

            Convert the following content about {topic} into {notes_style}.

            Make the notes:
            1. 📌 Easy to understand for a beginner
            2. ✅ Highlight the most important points
            3. 💡 Include key definitions
            4. ⭐ Add a quick summary at the end

            Content:
            {content}
            """

            response = model.generate_content(prompt)
            st.success("Your study notes are ready!")
            st.markdown(response.text)
            st.download_button("Download Notes 📥", response.text, file_name="study_notes.txt")