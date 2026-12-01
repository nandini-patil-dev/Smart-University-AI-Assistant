
import streamlit as st
from pathlib import Path

from src.rag_pipeline import index_pdf, ask_question


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart University AI Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. LOAD CUSTOM CSS
# ==========================================

CSS_PATH = Path("assets/style.css")

if CSS_PATH.exists():
    css = CSS_PATH.read_text(encoding="utf-8")

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )


# ==========================================
# 3. APPLICATION CONFIGURATION
# ==========================================

DOCUMENT_FOLDER = Path("data/documents")
DOCUMENT_FOLDER.mkdir(parents=True, exist_ok=True)


# Initialize Streamlit session state

if "messages" not in st.session_state:
    st.session_state.messages = []

if "processed_documents" not in st.session_state:
    st.session_state.processed_documents = []

if "total_chunks" not in st.session_state:
    st.session_state.total_chunks = 0


# ==========================================
# 4. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## 🎓 University AI")
    st.caption("Your academic knowledge assistant")

    st.divider()

    st.markdown("### 📚 Document Library")

    uploaded_files = st.file_uploader(
        "Upload your university PDFs",
        type=["pdf"],
        accept_multiple_files=True,
        key="university_pdf_uploader"
    )

    if st.button(
        "⚡ Process Documents",
        use_container_width=True
    ):

        if not uploaded_files:

            st.warning("Please upload at least one PDF.")

        else:

            try:

                total_chunks = 0
                processed_names = []

                progress = st.progress(0)

                with st.spinner("Processing university documents..."):

                    for i, uploaded_file in enumerate(uploaded_files):

                        safe_name = Path(uploaded_file.name).name

                        file_path = DOCUMENT_FOLDER / safe_name

                        # Save uploaded PDF
                        file_path.write_bytes(
                            uploaded_file.getvalue()
                        )

                        # Index PDF into ChromaDB
                        chunks = index_pdf(file_path)

                        total_chunks += chunks
                        processed_names.append(safe_name)

                        progress.progress(
                            (i + 1) / len(uploaded_files)
                        )

                # Update session information
                st.session_state.processed_documents = sorted(
                    set(
                        st.session_state.processed_documents
                        + processed_names
                    )
                )

                st.session_state.total_chunks += total_chunks

                st.success("Documents indexed successfully!")

                st.info(
                    f"New chunks indexed: {total_chunks}"
                )

            except Exception as error:

                st.error(
                    f"Document processing failed: {error}"
                )


    st.divider()

    # ==========================================
    # PROCESSED DOCUMENTS
    # ==========================================

    st.markdown("### 📄 Processed Documents")

    if st.session_state.processed_documents:

        for document in st.session_state.processed_documents:

            st.markdown(f"📘 {document}")

        st.caption(
            f"Total chunks indexed in this session: "
            f"{st.session_state.total_chunks}"
        )

    else:

        st.caption("No documents processed in this session.")


    st.divider()

    # ==========================================
    # CLEAR CHAT
    # ==========================================

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()


    st.markdown("---")

    st.markdown(
        '<p class="status-text">'
        'Powered by Ollama • ChromaDB • RAG'
        '</p>',
        unsafe_allow_html=True
    )


# ==========================================
# 5. MAIN DASHBOARD HEADER
# ==========================================

st.markdown(
    """
    <div class="hero-card">
        <h1>Smart University AI Assistant</h1>
        <p>
            A centralized academic knowledge platform
            designed to help students explore university
            syllabi, regulations, notes and learning resources.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 6. DASHBOARD INFORMATION CARDS
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(
        """
        <div class="info-card">
            <h3>📚 Document Intelligence</h3>
            <p>Extract and understand university PDF documents.</p>
        </div>
        """,
        unsafe_allow_html=True
    )


with col2:

    st.markdown(
        """
        <div class="info-card">
            <h3>🤖 AI Powered Answers</h3>
            <p>Get answers grounded in your uploaded documents.</p>
        </div>
        """,
        unsafe_allow_html=True
    )


with col3:

    st.markdown(
        """
        <div class="info-card">
            <h3>🔎 Source References</h3>
            <p>Trace answers back to their original PDF pages.</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 7. CHAT SECTION
# ==========================================

st.markdown(
    '<div class="section-heading">'
    'Academic Knowledge Assistant'
    '</div>',
    unsafe_allow_html=True
)

st.caption(
    "Ask questions about your uploaded syllabus, notes, "
    "academic regulations or other university PDFs."
)


# ==========================================
# 8. DISPLAY CONVERSATION HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        # Display sources for assistant messages

        if message["role"] == "assistant":

            sources = message.get("sources", [])

            if sources:

                with st.expander("📚 View Source Documents"):

                    for source in sources:

                        st.markdown(
                            f"""
                            **Document:** {source['document']}

                            **Page:** {source['page']}
                            """
                        )


# ==========================================
# 9. QUESTION INPUT
# ==========================================

question = st.chat_input(
    "Ask anything about your university documents..."
)


if question:

    # ======================================
    # SAVE USER MESSAGE
    # ======================================

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)


    # ======================================
    # GENERATE AI RESPONSE
    # ======================================

    with st.chat_message("assistant"):

        try:

            with st.spinner(
                "Understanding your question and searching documents..."
            ):

                # Previous conversation, excluding current question
                history = st.session_state.messages[:-1]

                # Call RAG pipeline
                result = ask_question(
                    question,
                    history=history
                )

                answer = result["answer"]

                sources = result.get("sources", [])


            # Display generated answer
            st.markdown(answer)


            # ==================================
            # DISPLAY SOURCE REFERENCES
            # ==================================

            if sources:

                with st.expander("📚 View Source Documents"):

                    for source in sources:

                        st.markdown(
                            f"""
                            **Document:** {source['document']}

                            **Page:** {source['page']}
                            """
                        )


            # ==================================
            # SAVE ASSISTANT MESSAGE
            # ==================================

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                }
            )


        except Exception as error:

            st.error(
                f"Unable to generate answer: {error}"
            )

            # Remove unanswered user message
            if (
                st.session_state.messages
                and st.session_state.messages[-1]["role"] == "user"
            ):

                st.session_state.messages.pop()


# ==========================================
# 10. FOOTER
# ==========================================

st.markdown(
    """
    <div class="footer">
        Smart University AI Assistant |
        Built with Python, Streamlit, Ollama and RAG
    </div>
    """,
    unsafe_allow_html=True
)
