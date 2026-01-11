import streamlit as st
import os

from document_loader.pdf_reader import extract_text_from_pdf
from text_processing.cleaner import clean_text
from text_processing.chunker import chunk_text
from tts.voice_engine import generate_audio

st.title("AI Study Companion (CAT / UPSC)")

exam = st.selectbox("Choose Exam", ["UPSC", "CAT"])
uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    os.makedirs("storage/documents", exist_ok=True)
    path = f"storage/documents/{uploaded_file.name}"

    with open(path, "wb") as f:
        f.write(uploaded_file.read())

if st.button("Generate Audio"):
    text = extract_text_from_pdf(path)

    if not text.strip():
        st.error("❌ This PDF contains scanned images. Text-to-speech needs selectable text.")
        st.info("Tip: Use a text-based PDF or enable OCR.")
        st.stop()

    cleaned = clean_text(text)
    chunks = chunk_text(cleaned)

    audio_files = generate_audio(chunks)

    for audio in audio_files:
        st.audio(audio, format="audio/mp3")



