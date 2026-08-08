import os

import fitz
import pytesseract

from docx import Document
from PIL import Image, ImageOps


pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def parse_file(file_path: str):
    """
    Detect file type and call the appropriate parser.
    """

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return parse_pdf(file_path)

    elif extension == ".docx":
        return parse_docx(file_path)

    elif extension == ".txt":
        return parse_txt(file_path)

    elif extension in [".png", ".jpg", ".jpeg"]:
        return parse_image(file_path)

    else:
        raise ValueError(f"Unsupported file format: {extension}")


def parse_pdf(file_path: str):
    """
    Extract text from PDF.
    """

    document = fitz.open(file_path)

    text = ""

    for page in document:
        text += page.get_text() + "\n"

    document.close()

    return text.strip()


def parse_docx(file_path: str):
    """
    Extract text from DOCX.
    """

    document = Document(file_path)

    paragraphs = []

    for paragraph in document.paragraphs:

        if paragraph.text.strip():
            paragraphs.append(paragraph.text.strip())

    return "\n".join(paragraphs)


def parse_txt(file_path: str):
    """
    Read TXT file.
    """

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        text = file.read()

    return text.strip()


def parse_image(file_path: str):
    """
    OCR for JPG / PNG images.
    """

    image = Image.open(file_path)

    image = ImageOps.grayscale(image)

    text = pytesseract.image_to_string(
        image,
        lang="eng"
    )

    return text.strip()