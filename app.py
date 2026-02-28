import streamlit as st
from gpt4all import GPT4All
import pdfplumber

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="Contract Analysis Chatbot", page_icon="📄", layout="wide")

st.title("📄 Contract Analysis Chatbot (Local LLM + RAG)")
st.write("Upload a contract and chat with it — runs 100% offline!")


@st.cache_resource
def load_model() -> GPT4All:
    """Load and cache the local TinyLlama model."""
    return GPT4All("Llama-3.2-1B-Instruct-Q4_0.gguf")


def get_relevant_chunks(contract_text: str, question: str, chunk_size: int = 100, top_k: int = 3) -> str:
    """Return concatenated contract chunks most relevant to the question using keyword overlap."""
    words = contract_text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i : i + chunk_size])
        chunks.append(chunk)

    question_words = set(question.lower().split())
    scored = []
    for chunk in chunks:
        chunk_words = set(chunk.lower().split())
        score = len(question_words & chunk_words)
        scored.append((score, chunk))

    scored.sort(reverse=True)
    return " ".join([c for _, c in scored[:top_k]])


def ask_contract(question: str, contract_text: str, model: GPT4All) -> str:
    """Ask a question about the contract using the local GPT4All model with RAG context."""
    context = get_relevant_chunks(contract_text, question)

    prompt = (
        "You are a legal contract analyst. Answer based ONLY on this contract excerpt. "
        "Be concise. If not found say 'Not found in contract.'\n"
        f"Excerpt: {context}\n"
        f"Question: {question}\n"
        "Answer:"
    )

    try:
        with model.chat_session():
            response = model.generate(prompt, max_tokens=300, temp=0.1)
        return response.strip()
    except Exception as exc:
        st.error(f"Failed to generate a response from the local model: {exc}")
        return "Sorry, I could not analyze the contract due to a local model error."


def initialize_session_state() -> None:
    """Ensure required keys exist in Streamlit session state."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "contract_text" not in st.session_state:
        st.session_state.contract_text = ""


initialize_session_state()
model = load_model()

# ── Sidebar: File Upload, Clear Chat, Samples ────────────────────────────────
with st.sidebar:
    st.header("📂 Upload Contract")
    uploaded = st.file_uploader(
        "Upload contract file",
        type=["txt", "pdf"],
        label_visibility="collapsed",
    )

    if uploaded:
        if uploaded.type == "application/pdf":
            text = ""
            with pdfplumber.open(uploaded) as pdf:
                for page in pdf.pages:
                    extracted = page.extract_text()
                    if extracted:
                        text += extracted + "\n"
        else:
            text = uploaded.read().decode("utf-8", errors="ignore")

        st.session_state.contract_text = text
        st.success("✅ Document processed successfully!")

        with st.expander("📜 Preview Contract"):
            st.text_area(
                "Contract Text",
                text[:2000] + ("..." if len(text) > 2000 else ""),
                height=300,
                label_visibility="collapsed",
            )

    if st.session_state.contract_text:
        st.info(f"📝 Contract loaded: {len(st.session_state.contract_text)} characters")

        if st.button("🗑️ Clear Chat"):
            st.session_state.messages = []
            st.rerun()

    st.markdown("---")
    st.markdown("**💡 Sample Questions:**")
    st.markdown("- Who are the parties involved?")
    st.markdown("- What is the contract duration?")
    st.markdown("- What are the payment terms?")
    st.markdown("- What are the termination clauses?")
    st.markdown("- Which law governs this contract?")


# ── Chat UI ───────────────────────────────────────────────────────────────────
if not st.session_state.contract_text:
    st.info("👈 Please upload a contract file from the sidebar to start chatting.")
else:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    if question := st.chat_input("Ask something about the contract..."):
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing contract..."):
                answer = ask_contract(question, st.session_state.contract_text, model)
            st.write(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})