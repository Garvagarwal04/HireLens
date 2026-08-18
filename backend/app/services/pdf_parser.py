import fitz

def extract_pdf_text(path: str) -> str:
    doc = fitz.open(path)
    text = "\n".join(page.get_text() for page in doc).strip()
    doc.close()
    if not text:
        raise ValueError("Could not extract text from the PDF")
    return text
