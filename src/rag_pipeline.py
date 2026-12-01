
from pathlib import Path

from src.document_loader import load_pdf
from src.text_chunker import split_text
from src.vector_store import store_chunks
from src.ollama_client import generate_answer
from src.hybrid_search import hybrid_search


def rewrite_question(question, history=None):
    """
    Rewrite a follow-up question into a standalone question
    using the previous conversation.
    """

    if not history:
        return question

    conversation = ""

    for message in history[-6:]:
        role = message.get("role", "")
        content = message.get("content", "")

        content = content[:1000]

        conversation += f"{role}: {content}\n"

    prompt = f"""
You are a question rewriting assistant.

Rewrite the latest student question as a standalone question.

Use the conversation history to understand references
such as it, its, they, this topic, and that concept.

Rules:
1. Preserve the student's original meaning.
2. Do not answer the question.
3. Do not introduce information not present in the conversation.
4. If the question is already standalone, return it unchanged.
5. Return only the rewritten question.

CONVERSATION HISTORY:
{conversation}

LATEST STUDENT QUESTION:
{question}

STANDALONE QUESTION:
"""

    try:
        rewritten = generate_answer(prompt).strip()

        if rewritten:
            return rewritten

        return question

    except Exception as error:
        print("Question rewriting failed:", error)
        return question


def index_pdf(file_path):
    """
    Extract PDF text, split it into chunks,
    and store the chunks in ChromaDB.
    """

    file_path = Path(file_path)
    source = file_path.name

    pages = load_pdf(str(file_path))

    all_chunks = []

    for page in pages:

        page_text = page["text"]

        chunks = split_text(
            page_text,
            chunk_size=800,
            overlap=150
        )

        for index, chunk in enumerate(chunks):

            all_chunks.append({
                "id": f"{source}_p{page['page']}_c{index}",
                "text": chunk,
                "source": source,
                "page": page["page"],
                "chunk": index
            })

    total = store_chunks(all_chunks)

    return total


def ask_question(question, history=None):
    """
    Rewrite the question, retrieve relevant chunks using
    hybrid search, and generate a source-supported answer.
    """

    conversation = ""

    if history:
        for message in history[-6:]:
            conversation += (
                f"{message['role']}: "
                f"{message['content']}\n"
            )

    # STEP 1: Rewrite the question using conversation history.
    search_question = rewrite_question(question, history)

    print("Original question:", question)
    print("Rewritten question:", search_question)

    # STEP 2: Retrieve relevant chunks using hybrid search.
    results = hybrid_search(search_question, top_k=4)

    if not results:
        return {
            "answer": (
                "No relevant information was found in your "
                "processed documents. Please check your PDFs "
                "or try asking a different question."
            ),
            "sources": [],
            "contexts": []
        }

    # STEP 3: Prepare retrieved document context.
    context = ""

    for index, item in enumerate(results, start=1):

        metadata = item["metadata"]

        context += f"""
SOURCE {index}

Document: {metadata['source']}
Page: {metadata['page']}

Content:
{item['text']}

-----------------------
"""

    # STEP 4: Generate an answer using the retrieved context.
    prompt = f"""
You are a Smart University AI Assistant.

Answer the student's question using only the provided
university document context.

PREVIOUS CONVERSATION:
{conversation}

DOCUMENT CONTEXT:
{context}

STUDENT QUESTION:
{question}

IMPORTANT RULES:

1. Use only the provided document context.
2. Do not invent information.
3. If the answer is unavailable, clearly say so.
4. Cite the actual document filename.
5. Cite the original PDF page number.
6. Never invent a page number.
7. Use citations in this format:
   [Document: filename, Page: number]
8. Give a clear and structured answer.
"""

    answer = generate_answer(prompt)

    # STEP 5: Collect unique document and page references.
    unique_sources = {}

    for item in results:

        metadata = item["metadata"]

        document_name = metadata["source"]
        page_number = int(metadata["page"])

        key = (document_name, page_number)

        if key not in unique_sources:

            unique_sources[key] = {
                "document": document_name,
                "page": page_number,
                "chunk": metadata["chunk"]
            }

    # STEP 6: Return answer, sources, and contexts.
    return {
        "answer": answer,
        "sources": list(unique_sources.values()),
        "contexts": [item["text"] for item in results]
    }
