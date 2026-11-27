
import requests
import streamlit as st

# ============================================================
# NEXAMIND - ENTERPRISE AI DOCUMENT INTELLIGENCE
# ============================================================

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="NexaMind | Enterprise AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# SESSION STATE
# ============================================================

defaults = {
    "document_id": None,
    "filename": None,
    "chat_history": [],
    "question_input": "",
    "selected_question": "Select a question..."
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ============================================================
# PROFESSIONAL ENTERPRISE THEME
# ============================================================

st.markdown("""
<style>

/* GLOBAL */
.stApp {
    background-color: #F2F5F9;
    color: #243B53;
    font-family: Arial, sans-serif;
}

[data-testid="stAppViewContainer"] {
    background: #F2F5F9;
}

[data-testid="stMain"] {
    background: #F2F5F9;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #10243A;
    border-right: 1px solid #263F59;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #D7E2EE !important;
}

/* HEADINGS */
h1, h2, h3, h4 {
    color: #163653 !important;
    font-weight: 700 !important;
}

/* BRAND */
.brand-title {
    color: #163653;
    font-size: 36px;
    font-weight: 800;
    letter-spacing: -1px;
}

.brand-subtitle {
    color: #647B92;
    font-size: 15px;
    margin-top: 5px;
}

.eyebrow {
    color: #1769AA;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DCE5EF;
    border-radius: 12px;
    padding: 18px;
}

[data-testid="stMetricLabel"] {
    color: #647B92 !important;
}

[data-testid="stMetricValue"] {
    color: #163653 !important;
    font-weight: 700;
}

/* FILE UPLOADER */
[data-testid="stFileUploader"] {
    background: #FFFFFF;
    border: 1px solid #CBD8E5;
    border-radius: 10px;
    padding: 12px;
}

[data-testid="stFileUploader"] section {
    background: #F5F8FC;
    border: 1px dashed #91AFCB;
    border-radius: 8px;
}

[data-testid="stFileUploader"] * {
    color: #243B53 !important;
}

[data-testid="stFileUploader"] button {
    background: #174F80 !important;
    color: #FFFFFF !important;
    border: none;
    border-radius: 7px;
}

/* BUTTONS */
.stButton button {
    background: #1769AA;
    color: #FFFFFF !important;
    border: 1px solid #1769AA;
    border-radius: 7px;
    font-weight: 600;
    min-height: 40px;
}

.stButton button:hover {
    background: #125486;
    border-color: #125486;
}

/* INPUTS */
.stTextInput input,
.stTextArea textarea,
.stSelectbox [data-baseweb="select"] {
    background: #FFFFFF !important;
    color: #243B53 !important;
    border: 1px solid #C8D5E2 !important;
    border-radius: 8px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #8295A8 !important;
}

/* CHAT */
[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #DFE7EF;
    border-radius: 12px;
    padding: 14px;
}

[data-testid="stChatMessage"] p {
    color: #243B53 !important;
}

/* ALERTS */
[data-testid="stAlert"] {
    border-radius: 8px;
}

[data-testid="stAlert"] p {
    color: #243B53 !important;
}

/* DIVIDERS */
hr {
    border-color: #D7E1EB !important;
}

/* LINKS */
.stApp a {
    color: #1769AA !important;
}

/* FOOTER */
.footer {
    color: #647B92;
    font-size: 12px;
    text-align: center;
    padding: 20px;
}

/* ===== FINAL COMPONENT COLOUR OVERRIDES ===== */

/* File uploader outer container */
[data-testid="stFileUploader"] {
    background: #FFFFFF !important;
    border: 1px solid #D5E0EB !important;
    border-radius: 12px !important;
    padding: 16px !important;
}

/* File uploader drop area */
[data-testid="stFileUploaderDropzone"] {
    background: #F8FAFD !important;
    border: 2px dashed #A9BDD2 !important;
    border-radius: 10px !important;
}

/* File uploader text */
[data-testid="stFileUploaderDropzone"] div,
[data-testid="stFileUploaderDropzone"] span,
[data-testid="stFileUploaderDropzone"] small,
[data-testid="stFileUploaderDropzone"] p {
    color: #243B53 !important;
}

/* Choose file button */
[data-testid="stFileUploaderDropzone"] button {
    background: #174F80 !important;
    color: #FFFFFF !important;
    border: 1px solid #174F80 !important;
    border-radius: 7px !important;
}

/* Text input and document ID */
.stTextInput input,
[data-baseweb="input"] input {
    background: #FFFFFF !important;
    color: #243B53 !important;
    -webkit-text-fill-color: #243B53 !important;
    border: 1px solid #B8C9D9 !important;
    border-radius: 8px !important;
}

/* Text area */
.stTextArea textarea {
    background: #FFFFFF !important;
    color: #243B53 !important;
    -webkit-text-fill-color: #243B53 !important;
    border: 1px solid #B8C9D9 !important;
}

/* Information and empty-library messages */
[data-testid="stAlert"] {
    background: #EAF2FA !important;
    border: 1px solid #C9DCEC !important;
    border-radius: 9px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #243B53 !important;
}

/* All normal buttons */
.stButton button {
    background: #174F80 !important;
    color: #FFFFFF !important;
    border: 1px solid #174F80 !important;
    border-radius: 8px !important;
}

/* Button hover */
.stButton button:hover {
    background: #103C63 !important;
    color: #FFFFFF !important;
}

/* Select boxes */
[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    color: #243B53 !important;
    border-color: #B8C9D9 !important;
}

/* Keep labels readable */
.stApp label,
.stApp [data-testid="stMarkdownContainer"] p {
    color: #243B53;
}


</style>
""", unsafe_allow_html=True)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def backend_available():
    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False


def upload_document(uploaded_file):
    try:
        with st.spinner("Uploading and indexing your document..."):
            response = requests.post(
                f"{API_URL}/documents/upload",
                files={
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                },
                timeout=180
            )

        if response.status_code == 200:
            data = response.json()

            st.session_state.document_id = data["document_id"]
            st.session_state.filename = data["filename"]
            st.session_state.chat_history = []

            st.success("Document uploaded and indexed successfully.")

            st.write("**Document:**", data["filename"])
            st.write("**Document ID:**", data["document_id"])
            st.write("**Pages:**", data.get("total_pages", "N/A"))
            st.write("**Chunks:**", data.get("total_chunks", "N/A"))

        else:
            st.error(f"Upload failed: {response.text}")

    except requests.exceptions.RequestException as error:
        st.error(f"Backend connection failed: {error}")


def ask_nexamind(document_id, question):
    try:
        with st.spinner("NexaMind is analysing your question..."):
            response = requests.post(
                f"{API_URL}/documents/{document_id}/ask",
                json={"question": question},
                timeout=180
            )

        if response.status_code == 200:
            data = response.json()

            answer = data.get(
                "answer",
                "No answer was generated."
            )

            sources = data.get("sources", [])

            st.session_state.chat_history.append({
                "role": "user",
                "content": question
            })

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": answer,
                "sources": sources
            })

            st.session_state.question_input = ""
            st.rerun()

        else:
            st.error(
                f"AI request failed ({response.status_code}): "
                f"{response.text}"
            )

    except requests.exceptions.RequestException as error:
        st.error(f"Could not connect to NexaMind: {error}")


# ============================================================
# SIDEBAR - DOCUMENT WORKSPACE
# ============================================================

with st.sidebar:

    st.markdown(
        '<div style="font-size:30px;font-weight:800;">🧠 NexaMind</div>',
        unsafe_allow_html=True
    )

    st.caption("ENTERPRISE AI DOCUMENT INTELLIGENCE")

    st.divider()

    st.markdown("### DOCUMENT WORKSPACE")
    st.write("Upload a document to begin.")

    uploaded_file = st.file_uploader(
        "Choose a PDF document",
        type=["pdf"],
        help="PDF documents are currently supported."
    )

    if st.button(
        "Upload and index document",
        use_container_width=True
    ):
        if uploaded_file is None:
            st.warning("Please select a PDF first.")
        else:
            upload_document(uploaded_file)

    st.divider()

    st.markdown("### ACTIVE DOCUMENT")

    manual_id = st.text_input(
        "Document ID",
        placeholder="Enter an existing document ID"
    )

    if manual_id.strip():
        try:
            active_document_id = int(manual_id)
            st.session_state.document_id = active_document_id
        except ValueError:
            active_document_id = None
            st.error("Document ID must be a number.")
    else:
        active_document_id = st.session_state.document_id

    if active_document_id:
        st.success(f"Document selected: #{active_document_id}")

        if st.session_state.filename:
            st.caption(st.session_state.filename)
    else:
        st.info("No document selected.")

    st.divider()

    st.markdown("### PLATFORM SERVICES")
    st.caption("FastAPI  ·  PostgreSQL")
    st.caption("ChromaDB  ·  Gemini")

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()


# ============================================================
# MAIN HEADER
# ============================================================

st.markdown(
    '<div class="eyebrow">ENTERPRISE DOCUMENT INTELLIGENCE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="brand-title">NexaMind</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="brand-subtitle">'
    'Your intelligent workspace for document understanding and AI-powered insights.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

# ============================================================
# PLATFORM OVERVIEW
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI ENGINE", "Gemini", "Generative AI")

with col2:
    st.metric("VECTOR SEARCH", "ChromaDB", "Semantic retrieval")

with col3:
    status = "Online" if backend_available() else "Offline"
    st.metric("BACKEND", status, "FastAPI service")

st.divider()


# ============================================================
# DOCUMENT OVERVIEW
# ============================================================

st.markdown("## AI Document Assistant")
st.caption(
    "Ask questions and explore information inside your uploaded documents."
)

if active_document_id:
    st.success(f"Active document: #{active_document_id}")
else:
    st.info("Upload a PDF or enter an existing document ID to get started.")


# ============================================================
# SUGGESTED QUESTIONS
# ============================================================

st.markdown("## Suggested Questions")

suggestions = [
    "Give me a complete overview of this document.",
    "Explain all the technical skills mentioned in this resume.",
    "Explain every project in detail.",
    "Explain my internship experience.",
    "Summarize my research paper.",
    "Generate technical interview questions and answers.",
    "Prepare a mock interview based on this resume.",
    "Identify my technical skill gaps.",
    "Explain my projects as if I were answering an interviewer.",
    "What should I learn to improve my job opportunities?",
    "What programming languages and frameworks are mentioned?",
    "Explain the education and certification details.",
    "What are the candidate's strongest technical areas?",
    "Generate HR interview questions based on this document.",
    "Explain the technical concepts mentioned in simple language."
]

selected_question = st.selectbox(
    "Choose a suggested question",
    ["Select a question..."] + suggestions
)

if st.button("Use suggested question"):
    if selected_question != "Select a question...":
        st.session_state.question_input = selected_question
        st.rerun()


# ============================================================
# AI CONVERSATION
# ============================================================

st.markdown("## AI Conversation")

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("View document sources"):
                for source in message["sources"]:
                    st.write(
                        f"Document: {source.get('filename', 'Uploaded document')} "
                        f"| Page: {source.get('page_number', 'N/A')}"
                    )


question = st.text_area(
    "Ask NexaMind anything about your document",
    key="question_input",
    height=110,
    placeholder=(
        "For example: Explain my Java project, "
        "identify my technical skills, or prepare me for an interview."
    )
)

if st.button("Ask NexaMind", type="primary"):

    if not active_document_id:
        st.warning("Please upload a document or select an existing document.")

    elif not question.strip():
        st.warning("Please enter a question.")

    else:
        ask_nexamind(active_document_id, question.strip())


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    '<div class="footer">'
    'NexaMind Enterprise AI Document Intelligence<br>'
    'FastAPI · PostgreSQL · ChromaDB · Gemini · Streamlit'
    '</div>',
    unsafe_allow_html=True
)
