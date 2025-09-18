"""
Text_Extraction.py
This module handles extraction of text from the job description files.
"""
from pypdf import PdfReader
from docx import Document
from pdf2image import convert_from_bytes
import pytesseract
import tempfile

# Configure Tesseract OCR and Poppler paths (update if environment changes)
pytesseract.pytesseract.tesseract_cmd = r"YOUR_TESSERACT_PATH"

poppler_path = r"YOUR_POPPLER_PATH"


def temp_file_creation(f):
    """
    Save uploaded file as a temporary PDF and return its path.
    Useful for consistent handling of uploaded Streamlit files.
    """
    f.seek(0)
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(f.read())
        tmp_path = tmp_file.name
    return tmp_path


def pdf_contains_text(filee):
    """
    Check if a PDF contains selectable text (vs. scanned images).
    Returns True if text is detected on the first page.
    """
    filee.seek(0)
    reader = PdfReader(filee)
    if reader.pages:
        text = reader.pages[0].extract_text()
        if text:
            return True
    return False


def extract_text_from_docx(file_path):
    """Extract text from a DOCX file, preserving paragraph breaks."""
    doc = Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])


def extract_text_from_txt(uploaded_file):
    """Extract text from a TXT file uploaded via Streamlit."""
    uploaded_file.seek(0)
    text = uploaded_file.read().decode("latin-1")
    return text


def extract_selectable_text(file_path):
    """Extract text from a PDF with selectable text content."""
    text = ""
    with open(file_path, "rb") as file:
        pdf = PdfReader(file)
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text


def extract_non_selectable_text(file_path):
    """
    Extract text from a scanned (non-selectable) PDF using OCR.
    Converts PDF pages to images, then applies Tesseract OCR.
    """
    full_text = ""
    with open(file_path, "rb") as file:
        pages = convert_from_bytes(file.read(), poppler_path=poppler_path)
        for page_image in pages:
            text = pytesseract.image_to_string(page_image)
            cleaned_text = " ".join(text.split())  # normalize whitespace
            full_text += cleaned_text + "\n"
    return full_text


def extract_text(file):
    """
    Unified wrapper: detect file type and apply the correct extraction method.
    Supports TXT, DOCX, and PDF (selectable or scanned).
    """
    if file.name.endswith(".txt"):
        return extract_text_from_txt(file)
    elif file.name.endswith(".docx"):
        return extract_text_from_docx(file)
    elif file.name.endswith(".pdf"):
        temp_path = temp_file_creation(file)
        if pdf_contains_text(file):
            return extract_selectable_text(temp_path)
        else:
            return extract_non_selectable_text(temp_path)
    else:
        return ""
