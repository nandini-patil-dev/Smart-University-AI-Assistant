
from pypdf import PdfReader


def load_pdf(file_path):
    """
    Extract text from every page of a PDF.
    Return a list containing page text and page number.
    """

    reader = PdfReader(file_path)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text and text.strip():

            documents.append({
                "text": text,
                "page": page_number
            })

    return documents
