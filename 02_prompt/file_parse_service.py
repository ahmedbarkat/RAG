from pypdf import PdfReader
from document import Document


def parse_pdf(file_path):
    """
    Parses a PDF file and extracts its text content.

    Args:
        file_path (str): The path to the PDF file.

    Returns:
        str: The extracted text content.
    """
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def parse_docx(file_path):
    """
    Parses a DOCX file and extracts its text content.

    Args:
        file_path (str): The path to the DOCX file.

    Returns:
        str: The extracted text content.
    """
    doc = Document(file_path)
    text = ""
    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"
    return text


def parse_words(data:str):
    """
    Counts the number of words in the provided text data.

    Args:
        data (str): The text data to analyze.           

    """
    words = data.decode('utf-8').split()
    return len(words)    