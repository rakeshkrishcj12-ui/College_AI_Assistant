
import re


# FUNCTION 1: Clean unnecessary spaces
def clean_text(text):

    # Replace multiple spaces and line breaks with one space
    text = re.sub(r"\s+", " ", text)

    # Remove spaces from beginning and ending
    text = text.strip()

    return text


# FUNCTION 2: Split text into smaller chunks
def split_text(text, chunk_size=100, overlap=20):

    # Check valid settings
    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be between zero and chunk size.")

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        # Move forward while keeping the required overlap
        start = end - overlap

    return chunks
