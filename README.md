# AI Study Companion 

An AI-powered study companion that converts text-based study documents into high-quality audio, designed for CAT and UPSC aspirants.

The application enables learners to revise concepts hands-free while commuting or resting, and gracefully handles real-world document limitations such as scanned PDFs.

---

## Features

- Upload PDF study material
- Automatically extract and clean text
- Convert content into natural-sounding audio
- Chunk-wise audio playback for long documents
- Detects scanned/image-based PDFs and alerts the user
- Modular architecture (easy to upgrade TTS or add OCR)

---

## Why this project?

Many students struggle to revise lengthy PDFs due to screen fatigue.  
This project bridges that gap by enabling **audio-based revision**, while demonstrating real-world AI system design and robustness.

---

## Tech Stack

- **Python**
- **Streamlit** – UI
- **PyMuPDF** – PDF text extraction
- **Edge TTS (Microsoft Neural Voices)** – Text-to-Speech
- **Modular architecture** for scalability

---

## Important Note on PDFs

This application works with **text-based PDFs only**.

Scanned or image-based PDFs (e.g., WhatsApp scans) are automatically detected and rejected with a user-friendly message.  
OCR support is intentionally kept as a future enhancement to balance complexity and performance.

---

## How to Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
