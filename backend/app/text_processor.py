
import re
import unicodedata


def clean_text(text: str) -> str:
    """
    Clean extracted text by removing
    unnecessary whitespace and blank lines.
    """

    # Replace multiple spaces and tabs with one space
    text = re.sub(r"[ \t]+", " ", text)

    # Remove unnecessary spaces around newlines
    text = re.sub(r" *\n *", "\n", text)

    # Replace multiple consecutive newlines with one
    text = re.sub(r"\n+", "\n", text)

    # Remove leading and trailing whitespace
    text = text.strip()

    return text


def normalize_text(text: str) -> str:
    """
    Normalize Unicode characters and remove
    unwanted control characters.
    """

    # Normalize Unicode representation
    text = unicodedata.normalize("NFKC", text)

    # Replace non-breaking spaces with normal spaces
    text = text.replace("\u00a0", " ")

    # Remove unwanted control characters while
    # preserving newlines and tabs
    text = "".join(
        char for char in text
        if char in "\n\t" or not unicodedata.category(char).startswith("C")
    )

    return text


def preprocess_text(text: str) -> str:
    """
    Normalize and clean extracted resume text.
    """

    text = normalize_text(text)
    text = clean_text(text)

    return text
