
from pathlib import Path

from .resume_parser import extract_text_from_pdf
from .text_processor import preprocess_text


def process_resume(pdf_path: str | Path) -> str:
    """
    Extract and preprocess resume text.

    Args:
        pdf_path: Path to the resume PDF.

    Returns:
        Cleaned resume text.
    """

    # Step 1: Extract text from PDF
    resume_text = extract_text_from_pdf(pdf_path)

    # Step 2: Normalize and clean extracted text
    processed_text = preprocess_text(resume_text)

    return processed_text
