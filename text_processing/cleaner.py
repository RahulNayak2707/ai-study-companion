import re

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[•●▪■◆]', '', text)
    text = re.sub(r'\d+\s*/\s*\d+', '', text)  # page numbers
    return text.strip()
