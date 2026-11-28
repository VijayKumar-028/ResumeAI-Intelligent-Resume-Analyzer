
from pathlib import Path

import pymupdf


def extract_text_from_pdf(pdf_path: str | Path) -> str:
    """
    Extract text from all pages of a PDF resume.

    Args:
        pdf_path: Path to the uploaded PDF file.

    Returns:
        Extracted resume text as a string.

    Raises:
        FileNotFoundError: If the PDF does not exist.
        ValueError: If the PDF is invalid or contains no extractable text.
    """

    pdf_path = Path(pdf_path)

    # Check whether the file exists
    if not pdf_path.is_file():
        raise FileNotFoundError("Resume PDF not found.")

    # Check file extension
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    resume_text = ""

    try:
        with pymupdf.open(pdf_path) as doc:

            if doc.is_encrypted:
                raise ValueError("Password-protected PDFs are not supported.")

            for page in doc:
                page_text = page.get_text("text")
                resume_text += page_text + "\n" # type: ignore

    except pymupdf.FileDataError as exc:
        raise ValueError("The uploaded PDF is invalid or corrupted.") from exc

    # Remove unnecessary surrounding whitespace
    resume_text = resume_text.strip()

    if not resume_text:
        raise ValueError("No extractable text found in the PDF.")

    return resume_text

