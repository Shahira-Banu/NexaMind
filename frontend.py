
import requests
import streamlit as st
from datetime import datetime

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="NexaMind | Enterprise AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------

defaults = {
    "page": "Overview",
    "document_id": None,
    "filename": None,
    "uploads": [],
    "messages": [],
    "question_count": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------- DESIGN SYSTEM ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #142B45;
    --blue: #246DB2;
    --background: #F3F6FA;
    --white: #FFFFFF;
    --text: #24364B;
    --muted: #718198;
    --border: #DFE7F0;
    --green: #16845B;
}

html, body, [class*="css"] {
    font-family: Inter, sans-serif;
}

.stApp {
    background: var(--background) !important;
    color: var(--text) !important;
}

[data-testid="stHeader"] {
    background: #FFFFFF !important;
}

[data-testid="stSidebar"] {
    background: var(--navy) !important;
}

[data-testid="stSidebar"] * {
    color: #EDF3FA !important;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4, p, li, label {
    color: var(--text);
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p {
    color: #EDF3FA !important;
}

.brand {
    color: white !important;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -1px;
}

.brand-sub {
    color: #A9BCD2 !important;
    font-size: 9px;
    letter-spacing: 1.4px;
    margin-top: 5px;
}

.nav-caption {
    color: #91A9C4 !important;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin: 22px 0 10px;
}

.topbar {
    display: flex;
    justify-content: space-between;
    color: #718198;
    font-size: 11px;
    padding-bottom: 15px;
}

.page-title {
    color: #193451 !important;
    font-size: 29px;
    font-weight: 750;
}

.page-subtitle {
    color: #718198 !important;
    font-size: 12px;
    margin: 6px 0 22px;
}

.hero {
    background: linear-gradient(115deg, #142D4B, #24649B);
    border-radius: 13px;
    padding: 32px;
    margin: 8px 0 24px;
}

.hero-label {
    color: #C4DDF5 !important;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
}

.hero h1 {
    color: white !important;
    font-size: 31px;
    margin: 12px 0;
}

.hero p {
    color: #E0EBF6 !important;
    font-size: 13px;
    line-height: 1.8;
    max-width: 760px;
}

.section-title {
    color: #1C3856 !important;
    font-size: 18px;
    font-weight: 700;
    margin: 25px 0 14px;
}

.metric-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 18px;
    min-height: 110px;
}

.metric-label {
    color: #718198 !important;
    font-size: 10px;
    font-weight: 700;
}

.metric-value {
    color: #193A5D !important;
    font-size: 26px;
    font-weight: 750;
    margin-top: 10px;
}

.metric-note {
    color: #2774BD !important;
    font-size: 10px;
    margin-top: 4px;
}

.service-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 20px;
    min-height: 125px;
}

.service-card h3 {
    color: #203957 !important;
    font-size: 14px;
}

.service-card p {
    color: #718198 !important;
    font-size: 12px;
    line-height: 1.7;
}

.panel {
    background: white;
    border: 1px solid var(--border);
    border-radius: 11px;
    padding: 18px;
}

.status {
    background: #E7F5ED;
    color: #147A52 !important;
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 10px;
    font-weight: 700;
}

div.stButton > button {
    background: #246DB2 !important;
    color: white !important;
    border: 1px solid #246DB2 !important;
    border-radius: 7px;
    font-weight: 600;
}

div.stButton > button:hover {
    background: #194F83 !important;
    color: white !important;
}

.stTextInput input,
.stTextArea textarea,
[data-testid="stChatInput"] textarea {
    background: white !important;
    color: #24364B !important;
    -webkit-text-fill-color: #24364B !important;
    border: 1px solid #D5DFEA !important;
}

[data-testid="stChatInput"] {
    background: white !important;
    border: 1px solid #D5DFEA !important;
    border-radius: 10px !important;
}

[data-testid="stChatMessage"] {
    background: white !important;
    border: 1px solid #DFE7F0 !important;
    border-radius: 11px !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] span {
    color: #24364B !important;
    opacity: 1 !important;
}

[data-testid="stBottom"] {
    background: #F3F6FA !important;
}

[data-testid="stFileUploader"] {
    background: white !important;
    border: 1px dashed #A8BCD1;
    border-radius: 10px;
    padding: 12px;
}

[data-testid="stDataFrame"] {
    background: white !important;
    border: 1px solid var(--border);
    border-radius: 9px;
}

hr {
    border-color: var(--border) !important;
}

footer, #MainMenu {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HELPERS ----------------

def heading(title, subtitle):
    st.markdown(
        f'<div class="page-title">{title}</div>'
        f'<div class="page-subtitle">{subtitle}</div>',
        unsafe_allow_html=True
    )


def metric(label, value, note):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def service(icon, title, description):
    st.markdown(f"""
    <div class="service-card">
        <h3>{icon} &nbsp; {title}</h3>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


def upload_document(file):
    try:
        with st.spinner("Processing and indexing your document..."):
            response = requests.post(
                f"{API_URL}/documents/upload",
                files={
                    "file": (
                        file.name,
                        file.getvalue(),
                        "application/pdf"
                    )
                },
                timeout=240
            )

        if response.status_code != 200:
            st.error(f"Upload failed: {response.text}")
            return

        data = response.json()

        st.session_state.document_id = data["document_id"]
        st.session_state.filename = data["filename"]
        st.session_state.messages = []

        st.session_state.uploads.insert(0, {
            "ID": data["document_id"],
            "Document": data["filename"],
            "Pages": data.get("total_pages", 0),
            "Chunks": data.get("total_chunks", 0),
            "Uploaded": datetime.now().strftime("%d %b %Y %H:%M"),
            "Status": "Indexed"
        })

        st.success("Document uploaded and indexed successfully.")

    except requests.RequestException as error:
        st.error(f"Backend connection failed: {error}")


def ask_question(question):
    if not st.session_state.document_id:
        st.warning("Select a document first.")
        return False

    try:
        with st.spinner("Searching relevant passages and generating your answer..."):
            response = requests.post(
                f"{API_URL}/documents/{st.session_state.document_id}/ask",
                json={"question": question},
                timeout=240
            )

        if response.status_code != 200:
            st.error(f"AI request failed: {response.text}")
            return False

        data = response.json()

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        st.session_state.messages.append({
            "role": "assistant",
            "content": data.get("answer", "No answer generated."),
            "sources": data.get("sources", [])
        })

        st.session_state.question_count += 1
        return True

    except requests.RequestException as error:
        st.error(f"Backend connection failed: {error}")
        return False


def document_table():
    if st.session_state.uploads:
        st.dataframe(
            st.session_state.uploads,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No documents uploaded in this session yet.")


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        '<div class="brand">NexaMind</div>'
        '<div class="brand-sub">ENTERPRISE AI DOCUMENT INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown(
        '<div class="nav-caption">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    pages = [
        "Overview",
        "Documents",
        "AI Assistant",
        "Analytics",
        "Resume Intelligence",
        "Interview Preparation"
    ]

    selected = st.radio(
        "Navigation",
        pages,
        index=pages.index(st.session_state.page),
        label_visibility="collapsed"
    )

    if selected != st.session_state.page:
        st.session_state.page = selected
        st.rerun()

    st.divider()

    st.markdown(
        '<div class="nav-caption">ACTIVE DOCUMENT</div>',
        unsafe_allow_html=True
    )

    if st.session_state.document_id:
        st.markdown(
            '<span class="status">● DOCUMENT SELECTED</span>',
            unsafe_allow_html=True
        )
        st.caption(f"ID: {st.session_state.document_id}")
        st.caption(st.session_state.filename or "Selected document")
    else:
        st.caption("No active document")

    st.divider()

    st.markdown(
        '<div class="nav-caption">PLATFORM SERVICES</div>',
        unsafe_allow_html=True
    )

    st.caption("FastAPI · PostgreSQL")
    st.caption("ChromaDB · Gemini")

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ---------------- TOP BAR ----------------

st.markdown("""
<div class="topbar">
    <span>NEXAMIND / ENTERPRISE WORKSPACE</span>
    <span style="color:#16845B;font-weight:700;">● APPLICATION ACTIVE</span>
</div>
""", unsafe_allow_html=True)


# =========================================================
# OVERVIEW
# =========================================================

if st.session_state.page == "Overview":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">ENTERPRISE DOCUMENT INTELLIGENCE</div>
        <h1>Welcome to NexaMind</h1>
        <p>
        Transform documents into searchable knowledge.
        Upload documents, explore information through semantic search
        and interact with your knowledge using AI-powered conversations.
        </p>
    </div>
    """, unsafe_allow_html=True)

    total_docs = len(st.session_state.uploads)
    total_pages = sum(x["Pages"] for x in st.session_state.uploads)
    total_chunks = sum(x["Chunks"] for x in st.session_state.uploads)

    a, b, c, d = st.columns(4)

    with a:
        metric("DOCUMENTS", total_docs, "Successful session uploads")

    with b:
        metric("PAGES PROCESSED", total_pages, "Extracted PDF pages")

    with c:
        metric("CHUNKS INDEXED", total_chunks, "Processed passages")

    with d:
        metric("QUESTIONS ASKED", st.session_state.question_count, "Session activity")

    st.markdown(
        '<div class="section-title">Enterprise workspace</div>',
        unsafe_allow_html=True
    )

    a, b = st.columns(2)

    with a:
        service("▤", "Document workspace",
                "Upload, process and manage PDF documents.")

    with b:
        service("✦", "AI knowledge assistant",
                "Ask questions and receive contextual AI responses.")

    c, d = st.columns(2)

    with c:
        service("⌕", "Semantic retrieval",
                "Find relevant document passages using vector search.")

    with d:
        service("▥", "Analytics dashboard",
                "Explore document processing and session activity.")

    st.markdown(
        '<div class="section-title">Recent documents</div>',
        unsafe_allow_html=True
    )

    document_table()

    if st.button("Open document workspace"):
        st.session_state.page = "Documents"
        st.rerun()


# =========================================================
# DOCUMENTS
# =========================================================

elif st.session_state.page == "Documents":

    heading(
        "Document workspace",
        "Upload and manage documents in your AI workspace."
    )

    with st.container(border=True):

        st.markdown("### Upload document")

        uploaded = st.file_uploader(
            "Choose a PDF",
            type=["pdf"]
        )

        if st.button("Upload and index document"):
            if uploaded:
                upload_document(uploaded)
            else:
                st.warning("Please select a PDF.")

    st.markdown(
        '<div class="section-title">Document library</div>',
        unsafe_allow_html=True
    )

    document_table()

    st.markdown(
        '<div class="section-title">Select existing document</div>',
        unsafe_allow_html=True
    )

    doc_id = st.number_input(
        "Document ID",
        min_value=1,
        step=1,
        value=int(st.session_state.document_id or 1)
    )

    if st.button("Activate document"):
        st.session_state.document_id = int(doc_id)
        st.session_state.filename = None
        st.session_state.messages = []
        st.success(f"Document #{doc_id} selected.")


# =========================================================
# AI ASSISTANT
# =========================================================

elif st.session_state.page == "AI Assistant":

    heading(
        "AI document assistant",
        "Ask questions and explore information from your documents."
    )

    if not st.session_state.document_id:

        st.warning("Please upload or select a document first.")

        if st.button("Open documents"):
            st.session_state.page = "Documents"
            st.rerun()

    else:

        st.markdown(
            f'<div class="panel">'
            f'<span class="status">● ACTIVE DOCUMENT</span><br><br>'
            f'<b>{st.session_state.filename or "Document #" + str(st.session_state.document_id)}</b>'
            f'</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-title">Conversation</div>',
            unsafe_allow_html=True
        )

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

                if message.get("sources"):
                    with st.expander("View document sources"):
                        for source in message["sources"]:
                            st.write(source)

        question = st.chat_input(
            "Ask anything about your selected document..."
        )

        if question:
            if ask_question(question):
                st.rerun()

        with st.expander("Suggested questions"):

            suggestions = [
                "Give me a complete overview of this document.",
                "Explain all technical skills in this resume.",
                "Explain my Java project for an interview.",
                "Explain my internship experience.",
                "Summarise my research paper.",
                "Identify my technical skill gaps."
            ]

            for index, item in enumerate(suggestions):
                if st.button(
                    item,
                    key=f"suggestion_{index}",
                    use_container_width=True
                ):
                    if ask_question(item):
                        st.rerun()


# =========================================================
# ANALYTICS
# =========================================================

elif st.session_state.page == "Analytics":

    heading(
        "Analytics overview",
        "Explore document processing and assistant activity."
    )

    a, b, c = st.columns(3)

    with a:
        metric("DOCUMENTS", len(st.session_state.uploads),
               "Current session")

    with b:
        metric("PAGES", sum(x["Pages"] for x in st.session_state.uploads),
               "Processed pages")

    with c:
        metric("QUESTIONS", st.session_state.question_count,
               "Questions asked")

    st.markdown(
        '<div class="section-title">Document processing activity</div>',
        unsafe_allow_html=True
    )

    if st.session_state.uploads:
        st.bar_chart({
            "Pages": [x["Pages"] for x in st.session_state.uploads],
            "Chunks": [x["Chunks"] for x in st.session_state.uploads]
        })
    else:
        st.info("Upload documents to generate analytics.")

    document_table()

    st.caption("These are session-based metrics, not permanent cloud analytics.")


# =========================================================
# RESUME INTELLIGENCE
# =========================================================

elif st.session_state.page == "Resume Intelligence":

    heading(
        "Resume intelligence",
        "Explore your skills, projects and experience."
    )

    questions = [
        "Give me a complete overview of this resume.",
        "Explain all technical skills mentioned in this resume.",
        "Explain every project in detail for an interview.",
        "Explain my internship experience.",
        "Summarise my research paper.",
        "Identify my technical skill gaps.",
        "What should I learn next for software engineering jobs?",
        "Generate Java interview questions based on my resume.",
        "Generate Python interview questions based on my resume."
    ]

    if not st.session_state.document_id:
        st.warning("Select your resume in Documents first.")

    for index, question in enumerate(questions):
        if st.button(question, key=f"resume_{index}",
                     use_container_width=True):
            if ask_question(question):
                st.session_state.page = "AI Assistant"
                st.rerun()


# =========================================================
# INTERVIEW PREPARATION
# =========================================================

elif st.session_state.page == "Interview Preparation":

    heading(
        "Interview preparation",
        "Prepare for technical and HR interviews using your resume."
    )

    questions = [
        "Generate 10 technical interview questions and answers based on my resume.",
        "Conduct a mock Java interview. Ask one question at a time.",
        "Ask me Python programming interview questions.",
        "Help me explain my projects to an interviewer.",
        "Generate HR interview questions and sample answers.",
        "Identify my weaknesses for entry-level software engineering roles."
    ]

    if not st.session_state.document_id:
        st.warning("Select your resume in Documents first.")

    for index, question in enumerate(questions):
        if st.button(question, key=f"interview_{index}",
                     use_container_width=True):
            if ask_question(question):
                st.session_state.page = "AI Assistant"
                st.rerun()


# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div style="text-align:center;color:#718198;font-size:10px;">
NEXAMIND · ENTERPRISE AI DOCUMENT INTELLIGENCE<br><br>
FastAPI · PostgreSQL · ChromaDB · Gemini · Streamlit
</div>
""", unsafe_allow_html=True)
