
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text(text, chunk_size=800, overlap=150):
    """
    Split document text recursively while preserving
    paragraphs and sentences wherever possible.
    """

    if not text or not text.strip():
        return []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ],
        length_function=len
    )

    chunks = splitter.split_text(text)

    # Remove empty chunks.
    chunks = [
        chunk.strip()
        for chunk in chunks
        if chunk.strip()
    ]

    return chunks

