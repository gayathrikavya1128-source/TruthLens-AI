"""
TruthLens AI - Text Cleaning Utility
Provides standardized text preprocessing for both dataset training and real-time backend API inference.
"""

import re
import warnings
from bs4 import BeautifulSoup, MarkupResemblesLocatorWarning

# Filter spurious BeautifulSoup URL locator warnings
warnings.filterwarnings("ignore", category=MarkupResemblesLocatorWarning)

def clean_text(text: str) -> str:
    """
    Cleans raw news headline/article text while preserving important linguistic features.

    Steps:
    1. Handles null/empty values safely.
    2. Strips HTML markup artifacts (e.g. <p>, <br>).
    3. Normalizes repetitive whitespace characters.
    4. Converts text to lower case for vocabulary consistency.
    """
    if not isinstance(text, str) or not text.strip():
        return ""

    # 1. Remove HTML tags using BeautifulSoup
    cleaned = BeautifulSoup(text, "html.parser").get_text(separator=" ")

    # 2. Normalize URLs format (replace full URLs with a domain token or clean representation)
    cleaned = re.sub(r'https?://\S+|www\.\S+', ' ', cleaned)

    # 3. Replace multiple spaces and newlines with a single space
    cleaned = re.sub(r'\s+', ' ', cleaned)

    # 4. Strip leading and trailing whitespace and lowercase
    return cleaned.strip().lower()

def combine_headline_and_body(title: str, text: str) -> str:
    """
    Combines headline and article text into a single unified input string.
    """
    clean_title = clean_text(title)
    clean_body = clean_text(text)

    if clean_title and clean_body:
        return f"{clean_title} {clean_body}"
    return clean_title or clean_body
