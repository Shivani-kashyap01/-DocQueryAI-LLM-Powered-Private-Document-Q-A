import os
import shutil
import urllib.error
import urllib.request
from typing import Callable, Dict, List, Optional

import numpy as np
import streamlit as st
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from styles import (
    CUSTOM_CSS,
    format_file_size,
    render_assistant_header,
    render_document_list,
    render_sidebar_brand,
    render_source_card,
    render_stats_row,
    render_status_card,
    render_topbar_left,
    render_user_message,
    render_welcome_hero,
)

# Model configuration
DEFAULT_MODEL = "llama3.2:3b"
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# Starter questions displayed on the empty welcome screen (submitted to the real RAG pipeline)
STARTER_PROMPTS = [
    "Summarize the key highlights across the uploaded documents.",
    "What policies, guidelines, or eligibility rules are described?",
    "List any important dates, schedules, or deadlines mentioned.",
    "What reimbursement limits, allowances, or approval steps apply?",
]

# Try to import ollama, but make it optional
try:
    import ollama
    OLLAMA_AVAILABLE = True
except ImportError:
    OLLAMA_AVAILABLE = False

# Try different PDF libraries
try:
    import PyMuPDF as fitz
    PDF_LIBRARY = "PyMuPDF"
except ImportError:
    try:
        import fitz  # PyMuPDF
        PDF_LIBRARY = "PyMuPDF"
    except ImportError:
        try:
            import pdfplumber
            PDF_LIBRARY = "pdfplumber"
        except ImportError:
            try:
                import pypdf
                PDF_LIBRARY = "pypdf"
            except ImportError:
                PDF_LIBRARY = None


@st.cache_data(ttl=15, show_spinner=False)
def check_ollama_reachable(timeout: float = 0.6) -> bool:
    """Quickly check whether the local or configured Ollama server is reachable."""
    if not OLLAMA_AVAILABLE:
        return False

    host = os.environ.get("OLLAMA_HOST", "http://localhost:11434").strip().rstrip("/")
    if not host.startswith(("http://", "https://")):
        host = f"http://{host}"

    url = f"{host}/api/tags"
    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return 200 <= resp.status < 300
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return False


class RAGApp:
    def __init__(self):
        self.embedding_model = SentenceTransformer(EMBEDDING_MODEL_NAME)
        self.pdf_directory = "./pdf_inputs"
        self.chunk_size = 500
        self.chunk_overlap = 50

        # Create PDF directory if it doesn't exist
        os.makedirs(self.pdf_directory, exist_ok=True)

        # In-memory storage for documents and embeddings
        self.documents: List[str] = []
        self.embeddings: List[np.ndarray] = []
        self.metadata: List[Dict] = []

    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text from PDF file using available library"""
        if PDF_LIBRARY == "PyMuPDF":
            doc = fitz.open(pdf_path)
            text = ""
            for page in doc:
                text += page.get_text()
            doc.close()
            return text
        elif PDF_LIBRARY == "pdfplumber":
            text = ""
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
            return text
        elif PDF_LIBRARY == "pypdf":
            text = ""
            with open(pdf_path, "rb") as file:
                pdf_reader = pypdf.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() or ""
            return text
        else:
            raise ImportError(
                "No PDF library available. Please install PyMuPDF, pdfplumber, or pypdf."
            )

    def chunk_text(self, text: str) -> List[str]:
        """Split text into chunks for better retrieval"""
        words = text.split()
        chunks = []

        for i in range(0, len(words), self.chunk_size - self.chunk_overlap):
            chunk = " ".join(words[i : i + self.chunk_size])
            if chunk.strip():
                chunks.append(chunk.strip())

        return chunks

    def process_pdfs(
        self, progress_callback: Optional[Callable[[float, str], None]] = None
    ) -> int:
        """Process all PDFs in the input directory"""
        pdf_files = sorted(
            f for f in os.listdir(self.pdf_directory) if f.lower().endswith(".pdf")
        )

        if not pdf_files:
            return 0

        # Clear existing data
        self.documents = []
        self.embeddings = []
        self.metadata = []

        total_chunks = 0
        total_files = len(pdf_files)

        for file_idx, pdf_file in enumerate(pdf_files):
            pdf_path = os.path.join(self.pdf_directory, pdf_file)

            if progress_callback:
                progress_callback(
                    file_idx / total_files,
                    f"Extracting text ({file_idx + 1}/{total_files}): {pdf_file}",
                )

            # Extract text
            text = self.extract_text_from_pdf(pdf_path)

            # Create chunks
            chunks = self.chunk_text(text)

            if progress_callback:
                progress_callback(
                    (file_idx + 0.4) / total_files,
                    f"Embedding {len(chunks)} chunks ({file_idx + 1}/{total_files}): {pdf_file}",
                )

            # Create embeddings and store
            for i, chunk in enumerate(chunks):
                embedding = self.embedding_model.encode(chunk)

                self.documents.append(chunk)
                self.embeddings.append(embedding)
                self.metadata.append({"source": pdf_file, "chunk_id": i})
                total_chunks += 1

            if progress_callback:
                progress_callback(
                    (file_idx + 1) / total_files,
                    f"Indexed {pdf_file} ({len(chunks)} chunks)",
                )

        return total_chunks

    def retrieve_relevant_sources(
        self, query: str, n_results: int = 3
    ) -> List[Dict]:
        """Retrieve relevant document chunks along with source metadata and similarity scores"""
        if not self.documents:
            return []

        query_embedding = self.embedding_model.encode(query)

        # Calculate similarities
        similarities = []
        for embedding in self.embeddings:
            similarity = cosine_similarity([query_embedding], [embedding])[0][0]
            similarities.append(similarity)

        # Get top n_results
        top_indices = np.argsort(similarities)[-n_results:][::-1]

        results = []
        for i in top_indices:
            meta = self.metadata[i] if i < len(self.metadata) else {}
            results.append(
                {
                    "content": self.documents[i],
                    "source": meta.get("source", "Document"),
                    "chunk_id": meta.get("chunk_id", i),
                    "score": float(similarities[i]),
                }
            )
        return results

    def retrieve_relevant_chunks(self, query: str, n_results: int = 3) -> List[str]:
        """Retrieve relevant document chunks for the query"""
        return [
            item["content"]
            for item in self.retrieve_relevant_sources(query, n_results=n_results)
        ]

    def generate_response(self, query: str, context: List[str]) -> str:
        """Generate response using Ollama with retrieved context"""
        if not OLLAMA_AVAILABLE:
            return "Ollama is not available. Please install it with: pip install ollama"

        context_text = "\n\n".join(context)

        prompt = f"""Based on the following context from the documents, please answer the question. If the answer is not in the context, say so.

Context:
{context_text}

Question: {query}

Answer:"""

        try:
            response = ollama.chat(
                model=DEFAULT_MODEL,  # You can change this to any model you have
                messages=[{"role": "user", "content": prompt}],
            )
            return response["message"]["content"]
        except Exception as e:
            return (
                f"Error generating response: {str(e)}. "
                "Make sure Ollama is running and you have the llama3.2 model installed."
            )


def _list_pdf_items(pdf_directory: str, indexed_files: List[str]) -> List[Dict]:
    """Return sorted PDF file details with human-readable sizes and index state."""
    if not os.path.isdir(pdf_directory):
        return []

    indexed_set = set(indexed_files)
    items = []
    for fname in sorted(os.listdir(pdf_directory)):
        if not fname.lower().endswith(".pdf"):
            continue
        full_path = os.path.join(pdf_directory, fname)
        try:
            size_bytes = os.path.getsize(full_path)
        except OSError:
            size_bytes = 0
        items.append(
            {
                "name": fname,
                "size": format_file_size(size_bytes),
                "indexed": fname in indexed_set,
            }
        )
    return items


def _render_sources_expander(sources: List[Dict]) -> None:
    """Render expandable source reference cards for an assistant message."""
    if not sources:
        return

    count = len(sources)
    label = f"Sources ({count} passage retrieved)" if count == 1 else f"Sources ({count} passages retrieved)"
    with st.expander(label, expanded=False):
        cards = []
        for idx, item in enumerate(sources, 1):
            if isinstance(item, dict):
                cards.append(render_source_card(idx, item))
            else:
                cards.append(render_source_card(idx, {"content": str(item)}))
        st.markdown("".join(cards), unsafe_allow_html=True)


def _init_session_state() -> None:
    """Initialize required session state keys cleanly."""
    if "rag_app" not in st.session_state:
        with st.spinner(f"Initializing DocQueryAI & loading {EMBEDDING_MODEL_NAME}..."):
            st.session_state.rag_app = RAGApp()

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    if "indexed_files" not in st.session_state:
        st.session_state.indexed_files = []

    if "pending_prompt" not in st.session_state:
        st.session_state.pending_prompt = None

    if "process_notice" not in st.session_state:
        st.session_state.process_notice = None


def main():
    st.set_page_config(
        page_title="DocQueryAI — Private Document Q&A",
        page_icon="📄",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Inject DocQueryAI design system
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    # Ensure a PDF extraction backend is installed
    if not PDF_LIBRARY:
        st.markdown(render_sidebar_brand(), unsafe_allow_html=True)
        st.error(
            "No PDF library available. Please install PyMuPDF, pdfplumber, or pypdf."
        )
        st.stop()

    _init_session_state()

    rag_app: RAGApp = st.session_state.rag_app
    ollama_reachable = check_ollama_reachable() if OLLAMA_AVAILABLE else False

    # ── Sidebar: Branding, Status, Upload & Document Library ──────────────────
    with st.sidebar:
        st.markdown(render_sidebar_brand(), unsafe_allow_html=True)

        # System health overview
        st.markdown(
            '<div class="dq-section-label">System Status</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            render_status_card(
                pdf_library=PDF_LIBRARY,
                ollama_available=OLLAMA_AVAILABLE,
                ollama_reachable=ollama_reachable,
                model_name=DEFAULT_MODEL,
                embedding_name="MiniLM-L6-v2",
            ),
            unsafe_allow_html=True,
        )

        # Upload controls
        st.markdown(
            '<div class="dq-section-label">Upload Documents</div>',
            unsafe_allow_html=True,
        )
        uploaded_files = st.file_uploader(
            "Upload PDF files",
            type=["pdf"],
            accept_multiple_files=True,
            label_visibility="collapsed",
            help="Select one or more PDF documents to add to your local library.",
        )

        if uploaded_files:
            for uploaded_file in uploaded_files:
                safe_name = os.path.basename(uploaded_file.name)
                file_path = os.path.join(rag_app.pdf_directory, safe_name)
                with open(file_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
            st.success(f"Uploaded {len(uploaded_files)} file(s).")

        # Document library
        pdf_items = _list_pdf_items(rag_app.pdf_directory, st.session_state.indexed_files)
        pdf_files = [item["name"] for item in pdf_items]
        chunk_count = len(rag_app.documents)

        st.markdown(
            f'<div class="dq-section-label">'
            f'<span>Document Library</span>'
            f'<span class="dq-count-badge">{len(pdf_files)} PDF{"s" if len(pdf_files) != 1 else ""}</span>'
            f'</div>',
            unsafe_allow_html=True,
        )
        st.markdown(render_document_list(pdf_items), unsafe_allow_html=True)

        # Index stats
        st.markdown(
            render_stats_row(
                doc_count=len(st.session_state.indexed_files),
                chunk_count=chunk_count,
            ),
            unsafe_allow_html=True,
        )

        # Subtle hint when unindexed PDFs are present
        unindexed_count = sum(1 for item in pdf_items if not item["indexed"])
        if pdf_files and (chunk_count == 0 or unindexed_count > 0):
            st.markdown(
                f'<div class="dq-sidebar-hint">'
                f'{unindexed_count} file(s) pending indexing. '
                f'Click <strong>Process PDFs</strong> to update embeddings.'
                f'</div>',
                unsafe_allow_html=True,
            )

        # Display persistent result notice from last processing / reset action
        if st.session_state.process_notice:
            notice_type, notice_msg = st.session_state.process_notice
            if notice_type == "success":
                st.success(notice_msg)
            elif notice_type == "warning":
                st.warning(notice_msg)
            st.session_state.process_notice = None

        # Process PDFs button with multi-stage progress indicator
        if st.button("Process PDFs", type="primary", use_container_width=True):
            if not pdf_files:
                st.warning("No PDFs found to process.")
            else:
                with st.status("Processing PDF documents...", expanded=True) as status:
                    progress_bar = st.progress(0.0)
                    stage_text = st.empty()

                    def _on_progress(fraction: float, message: str) -> None:
                        progress_bar.progress(min(max(fraction, 0.0), 1.0))
                        stage_text.caption(message)

                    processed_chunks = rag_app.process_pdfs(progress_callback=_on_progress)
                    progress_bar.progress(1.0)

                    if processed_chunks > 0:
                        st.session_state.indexed_files = list(pdf_files)
                        st.session_state.process_notice = (
                            "success",
                            f"Processed {len(pdf_files)} PDF(s) into {processed_chunks} chunks!",
                        )
                        status.update(
                            label=f"Indexed {len(pdf_files)} PDF(s) into {processed_chunks} chunks",
                            state="complete",
                            expanded=False,
                        )
                        st.rerun()
                    else:
                        status.update(
                            label="No extractable text found",
                            state="error",
                            expanded=False,
                        )
                        st.warning("No PDFs found to process.")

        # Clear All Data (destructive reset — exact original behavior)
        with st.container(key="danger_btn"):
            if st.button(
                "Clear All Data",
                type="secondary",
                use_container_width=True,
                help="Deletes uploaded PDFs, clears embeddings, and resets chat history.",
            ):
                if os.path.exists(rag_app.pdf_directory):
                    shutil.rmtree(rag_app.pdf_directory)
                os.makedirs(rag_app.pdf_directory, exist_ok=True)

                # Clear in-memory data
                rag_app.documents = []
                rag_app.embeddings = []
                rag_app.metadata = []

                # Clear session state
                st.session_state.indexed_files = []
                st.session_state.chat_history = []
                st.session_state.pending_prompt = None
                st.session_state.process_notice = ("success", "All data cleared!")

                st.rerun()

        # Compact pipeline caption
        st.markdown(
            '<div class="dq-sidebar-footer">'
            '<strong>Local RAG Pipeline</strong><br>'
            'Chunk size: 500 words &middot; Overlap: 50<br>'
            'Retrieval: Top-3 cosine similarity<br>'
            'Inference runs privately on your machine.'
            '</div>',
            unsafe_allow_html=True,
        )

    # ── Main Workspace Header Bar ─────────────────────────────────────────────
    header_col, action_col = st.columns([5, 1.3], vertical_alignment="center")
    with header_col:
        st.markdown(
            render_topbar_left(
                indexed_doc_count=len(st.session_state.indexed_files),
                chunk_count=len(rag_app.documents),
                ollama_available=OLLAMA_AVAILABLE,
                ollama_reachable=ollama_reachable,
                model_name=DEFAULT_MODEL,
            ),
            unsafe_allow_html=True,
        )
    with action_col:
        with st.container(key="topbar_actions"):
            if st.button(
                "Clear Chat",
                key="clear_chat_btn",
                type="secondary",
                use_container_width=True,
                disabled=len(st.session_state.chat_history) == 0,
                help="Clear conversation history while keeping uploaded and indexed PDFs.",
            ):
                st.session_state.chat_history = []
                st.session_state.pending_prompt = None
                st.rerun()

    # Helpful contextual notice if Ollama package is missing or server unreachable
    if not OLLAMA_AVAILABLE:
        st.warning(
            "Ollama Python package is not installed (`pip install ollama`). "
            "Document indexing works, but AI answer generation will be unavailable."
        )
    elif not ollama_reachable:
        st.info(
            f"Ollama server is not reachable right now. Start Ollama and ensure "
            f"`{DEFAULT_MODEL}` is installed (`ollama pull {DEFAULT_MODEL}`) to generate answers."
        )

    # ── Empty Welcome State or Conversation Thread ────────────────────────────
    if not st.session_state.chat_history:
        has_indexed = len(rag_app.documents) > 0
        pending_count = len(pdf_files)
        st.markdown(
            render_welcome_hero(has_indexed=has_indexed, pending_count=pending_count),
            unsafe_allow_html=True,
        )

        # Clickable starter prompts when documents are indexed
        if has_indexed:
            st.markdown(
                '<div class="dq-prompts-label">Try asking</div>',
                unsafe_allow_html=True,
            )
            with st.container(key="prompt_grid"):
                row1 = st.columns(2, gap="small")
                row2 = st.columns(2, gap="small")
                grid_cols = row1 + row2
                for idx, starter in enumerate(STARTER_PROMPTS):
                    with grid_cols[idx]:
                        if st.button(starter, key=f"starter_{idx}", use_container_width=True):
                            st.session_state.pending_prompt = starter
                            st.rerun()
    else:
        for message in st.session_state.chat_history:
            if message["role"] == "user":
                st.markdown(render_user_message(message["content"]), unsafe_allow_html=True)
            else:
                with st.chat_message("assistant"):
                    st.markdown(render_assistant_header(DEFAULT_MODEL), unsafe_allow_html=True)
                    st.markdown(message["content"])
                    _render_sources_expander(message.get("sources", []))

    # ── Chat Input & RAG Execution ────────────────────────────────────────────
    typed_prompt = st.chat_input("Ask a question about your documents...")
    prompt = typed_prompt
    if not prompt and st.session_state.pending_prompt:
        prompt = st.session_state.pending_prompt
        st.session_state.pending_prompt = None

    if prompt:
        # Append and display user message immediately
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        st.markdown(render_user_message(prompt), unsafe_allow_html=True)

        # Generate assistant response with live multi-stage progress indicator
        with st.chat_message("assistant"):
            status_slot = st.empty()
            with status_slot.status("Searching documents for relevant passages...", expanded=False) as gen_status:
                relevant_sources = rag_app.retrieve_relevant_sources(prompt)
                relevant_chunks = [item["content"] for item in relevant_sources]

                if not relevant_chunks:
                    gen_status.update(label="No indexed passages found", state="complete")
                    response = (
                        "I couldn't find any relevant information in the uploaded documents. "
                        "Please make sure you have uploaded and processed PDF files."
                    )
                else:
                    gen_status.update(
                        label=f"Generating response with {DEFAULT_MODEL}...",
                        state="running",
                    )
                    response = rag_app.generate_response(prompt, relevant_chunks)
                    gen_status.update(label="Done", state="complete")

            status_slot.empty()
            st.markdown(render_assistant_header(DEFAULT_MODEL), unsafe_allow_html=True)
            st.markdown(response)

            if relevant_sources:
                _render_sources_expander(relevant_sources)

        # Persist response and sources so reference cards remain available on rerun
        st.session_state.chat_history.append(
            {
                "role": "assistant",
                "content": response,
                "sources": relevant_sources,
            }
        )

        # Refresh header state so Clear Chat immediately enables after the first message
        st.rerun()


if __name__ == "__main__":
    main()
