"""
Streamlit UI — Indian Cyber Law Legal Advisor
=============================================
Beautiful, production-ready chatbot interface with:
- Multilingual support (12 Indian languages)
- Conversation history
- Source citations with expandable details
- Confidence indicators
- Dark/Light theme
"""

import os
import time
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────────────────────────────────────────────
# Page Config (must be first Streamlit call)
# ─────────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="भारतीय साइबर कानून सलाहकार | Indian Cyber Law Advisor",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────
# Custom CSS — Premium Legal Theme
# ─────────────────────────────────────────────────────────────────

st.markdown("""
<style>
    /* Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Source+Sans+3:wght@300;400;600&display=swap');

    /* Global */
    html, body, [class*="css"] {
        font-family: 'Source Sans 3', sans-serif;
    }

    /* Main header */
    .main-header {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        color: #fff;
        padding: 2rem 2.5rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        position: relative;
        overflow: hidden;
    }
    .main-header::before {
        content: '⚖️';
        position: absolute;
        right: 2rem;
        top: 50%;
        transform: translateY(-50%);
        font-size: 5rem;
        opacity: 0.15;
    }
    .main-header h1 {
        font-family: 'Playfair Display', serif;
        font-size: 2rem;
        margin: 0;
        color: #e8c07d;
        text-shadow: 0 2px 8px rgba(0,0,0,0.3);
    }
    .main-header .subtitle {
        font-size: 0.95rem;
        color: #a8b4c0;
        margin-top: 0.4rem;
        font-weight: 300;
    }
    .main-header .flags {
        font-size: 1.5rem;
        margin-top: 0.8rem;
        letter-spacing: 0.3rem;
    }

    /* Chat bubbles */
    .chat-user {
        background: linear-gradient(135deg, #0f3460, #16213e);
        color: #ffffff;
        padding: 1rem 1.4rem;
        border-radius: 18px 18px 4px 18px;
        margin: 0.5rem 0 0.5rem 3rem;
        box-shadow: 0 4px 12px rgba(15, 52, 96, 0.3);
        font-size: 0.95rem;
        line-height: 1.6;
    }
    .chat-assistant {
        background: #ffffff;
        color: #1a1a2e;
        padding: 1.2rem 1.5rem;
        border-radius: 18px 18px 18px 4px;
        margin: 0.5rem 3rem 0.5rem 0;
        border: 1px solid #e8ecf0;
        box-shadow: 0 4px 16px rgba(0,0,0,0.06);
        font-size: 0.95rem;
        line-height: 1.7;
    }
    .chat-assistant h2, .chat-assistant h3 {
        color: #0f3460;
        font-family: 'Playfair Display', serif;
    }

    /* Source cards */
    .source-card {
        background: #f8f9ff;
        border: 1px solid #dde3f0;
        border-left: 4px solid #e8c07d;
        border-radius: 8px;
        padding: 0.8rem 1rem;
        margin: 0.4rem 0;
        font-size: 0.85rem;
    }
    .source-badge {
        display: inline-block;
        background: #0f3460;
        color: white;
        padding: 0.15rem 0.5rem;
        border-radius: 12px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-right: 0.3rem;
    }
    .confidence-high   { color: #27ae60; font-weight: 600; }
    .confidence-medium { color: #f39c12; font-weight: 600; }
    .confidence-low    { color: #e74c3c; font-weight: 600; }

    /* Disclaimer box */
    .disclaimer-box {
        background: linear-gradient(135deg, #fff3cd, #ffeeba);
        border: 1px solid #ffc107;
        border-radius: 10px;
        padding: 0.8rem 1.1rem;
        font-size: 0.85rem;
        color: #856404;
        margin-top: 1rem;
    }

    /* Language selector */
    .stSelectbox > div { border-radius: 10px; }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        color: white;
    }
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #e8c07d;
    }
    [data-testid="stSidebar"] .stMarkdown { color: #a8b4c0; }

    /* Quick topics */
    .topic-btn {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(232,192,125,0.3);
        border-radius: 8px;
        padding: 0.5rem 0.7rem;
        margin: 0.2rem 0;
        cursor: pointer;
        font-size: 0.82rem;
        color: #a8b4c0;
        width: 100%;
        text-align: left;
    }
    .topic-btn:hover {
        background: rgba(232,192,125,0.1);
        color: #e8c07d;
    }

    /* Input area */
    .stTextArea textarea {
        border: 2px solid #e8ecf0;
        border-radius: 12px;
        font-size: 0.95rem;
        font-family: 'Source Sans 3', sans-serif;
    }
    .stTextArea textarea:focus {
        border-color: #0f3460;
        box-shadow: 0 0 0 3px rgba(15, 52, 96, 0.1);
    }

    /* Buttons */
    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        font-family: 'Source Sans 3', sans-serif;
        transition: all 0.2s;
    }
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────
# Initialize RAG Pipeline
# ─────────────────────────────────────────────────────────────────

@st.cache_resource(show_spinner=False)
def load_rag_pipeline():
    """Load the RAG pipeline (cached across sessions)."""
    try:
        from utils.rag_pipeline import get_rag_pipeline
        return get_rag_pipeline(), None
    except Exception as e:
        return None, str(e)

@st.cache_data(show_spinner=False)
def get_ui_strings_cached(lang: str) -> dict:
    from utils.multilingual import multilingual_handler
    return multilingual_handler.get_ui_strings(lang)

# ─────────────────────────────────────────────────────────────────
# Session State
# ─────────────────────────────────────────────────────────────────

if "messages" not in st.session_state:
    st.session_state.messages = []
if "language" not in st.session_state:
    st.session_state.language = "en"
if "auto_detect" not in st.session_state:
    st.session_state.auto_detect = True
if "mode" not in st.session_state:
    st.session_state.mode = "general"

# ─────────────────────────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("## ⚖️ Legal Advisor")
    st.markdown("---")

    # Language Selection
    from utils.multilingual import SUPPORTED_LANGUAGES
    lang_options = {f"{info['native']} ({info['name']})": code
                    for code, info in SUPPORTED_LANGUAGES.items()}

    st.markdown("### 🌐 Language / भाषा")
    auto_detect = st.toggle("Auto-detect language", value=True, key="auto_detect_toggle")

    if not auto_detect:
        selected_lang_label = st.selectbox(
            "Select language",
            options=list(lang_options.keys()),
            index=0,
        )
        st.session_state.language = lang_options[selected_lang_label]
    else:
        st.session_state.language = "auto"
        st.caption("Language will be detected from your query")

    st.markdown("---")

    # Mode Selection
    st.markdown("### 🛠️ AI Mode / मोड")
    mode_options = {
        "⚖️ General Legal Advisory": "general",
        "📝 Draft Cyber Complaint": "complaint",
        "📄 Scan Legal Document": "document",
        "📰 Generate Awareness Article": "article"
    }
    selected_mode_label = st.selectbox(
        "Select assistant mode",
        options=list(mode_options.keys()),
        index=0,
    )
    st.session_state.mode = mode_options[selected_mode_label]
    
    if st.session_state.mode == "complaint":
        st.info("💡 **Complaint Mode**: Please provide incident details, financial loss, date, and suspect info.")
    elif st.session_state.mode == "document":
        st.info("💡 **Document Scanner**: Paste the text of the legal notice, summons, or policy here.")
    elif st.session_state.mode == "article":
        st.info("💡 **Article Generator**: Specify the cyber law topic you want to write about.")

    st.markdown("---")

    # Quick Topics
    st.markdown("### 📋 Quick Topics")

    topics = {
        "🔐 Hacking & Unauthorized Access": "What is the punishment for hacking under Section 66 of IT Act 2000?",
        "💳 Online Financial Fraud": "What to do if I am a victim of online banking fraud? What are my legal remedies?",
        "🔒 Data Protection Rights": "What are my rights under the Digital Personal Data Protection Act 2023?",
        "📱 Social Media Crimes": "Is sharing someone's private photos online without consent a crime in India?",
        "👁️ Cyber Stalking": "What is the law against cyber stalking in India?",
        "🏢 Company Data Breach": "What are a company's obligations if there is a data breach under Indian law?",
        "📋 File Complaint": "How do I file a cybercrime complaint in India?",
        "🔏 Identity Theft": "I think my identity has been stolen online. What are my legal options under IT Act?",
    }

    for label, query in topics.items():
        if st.button(label, key=f"topic_{label}", use_container_width=True):
            st.session_state.pending_query = query

    st.markdown("---")

    # Stats
    st.markdown("### 📊 Knowledge Base")
    rag, err = load_rag_pipeline()
    if rag:
        count = rag.vector_store.collection.count()
        st.metric("Legal Documents", count)
        st.metric("Languages Supported", len(SUPPORTED_LANGUAGES))
        st.metric("Laws Covered", "IT Act, DPDPA, IPC, IT Rules")
    else:
        st.error("⚠️ RAG pipeline not loaded")

    st.markdown("---")

    # Clear chat
    if st.button("🗑️ Clear Conversation", use_container_width=True, type="secondary"):
        st.session_state.messages = []
        if rag:
            rag.clear_history()
        st.rerun()

    st.markdown("---")
    st.caption("⚠️ This is AI-generated legal information, not formal legal advice. Always consult a licensed advocate for specific legal matters.")


# ─────────────────────────────────────────────────────────────────
# Main Content
# ─────────────────────────────────────────────────────────────────

# Header
st.markdown("""
<div class="main-header">
    <h1>Indian Cyber Law Legal Advisor</h1>
    <div class="subtitle">AI-powered guidance on IT Act, DPDPA, CERT-In Guidelines & More</div>
    <div class="flags">🇮🇳 &nbsp; भारतीय साइबर कानून सलाहकार</div>
</div>
""", unsafe_allow_html=True)

# Load pipeline
rag, error = load_rag_pipeline()

if error:
    st.error(f"""
    **Failed to load RAG pipeline:** {error}
    
    Please check:
    1. Your `.env` file has valid API keys
    2. Run `pip install -r requirements.txt`
    3. Check the logs for details
    """)
    st.stop()

# Welcome message
if not st.session_state.messages:
    with st.chat_message("assistant", avatar="⚖️"):
        st.markdown("""
        **Namaste! 🙏 Welcome to the Indian Cyber Law Legal Advisor**
        
        I can help you understand Indian cyber laws in **12 languages** including Hindi, Tamil, Telugu, Bengali, Marathi, Gujarati, Kannada, Malayalam, Punjabi, Urdu, and Odia.
        
        **You can ask me about:**
        - 🔐 **IT Act 2000** — Hacking, identity theft, cyber fraud, obscenity
        - 🛡️ **DPDPA 2023** — Data protection rights and company obligations  
        - 📱 **Social Media Laws** — Defamation, harassment, privacy violations
        - 📋 **Filing Complaints** — How to report cybercrime (Helpline: **1930**)
        - ⚖️ **Landmark Cases** — Shreya Singhal, Puttaswamy judgment
        - 🏢 **Corporate Compliance** — CERT-In obligations, IT Rules 2021
        
        **Try asking in Hindi:** *"साइबर क्राइम की शिकायत कैसे करें?"*
        """)

# Display chat history
for msg in st.session_state.messages:
    avatar = "👤" if msg["role"] == "user" else "⚖️"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

        # Show sources for assistant messages
        if msg["role"] == "assistant" and "sources" in msg:
            if msg["sources"]:
                with st.expander(f"📚 Legal Sources ({len(msg['sources'])} citations)", expanded=False):
                    for src in msg["sources"]:
                        confidence_pct = int(src["score"] * 100)
                        st.markdown(f"""
                        <div class="source-card">
                            <span class="source-badge">{src['source']}</span>
                            <span class="source-badge">{src['section']}</span>
                            <strong>Relevance: {confidence_pct}%</strong><br>
                            <small style="color:#666;">{src['snippet']}</small>
                        </div>
                        """, unsafe_allow_html=True)

        # Show metadata
        if msg["role"] == "assistant" and "meta" in msg:
            meta = msg["meta"]
            lang_name = SUPPORTED_LANGUAGES.get(meta.get("lang", "en"), {}).get("name", "English")
            conf = meta.get("confidence", "")
            conf_class = f"confidence-{conf}"
            cols = st.columns(4)
            cols[0].caption(f"🌐 Language: **{lang_name}**")
            cols[1].caption(f"📊 Confidence: <span class='{conf_class}'>{conf.upper()}</span>", unsafe_allow_html=True)
            cols[2].caption(f"📑 Docs retrieved: **{meta.get('chunks', 0)}**")
            if meta.get("translated"):
                cols[3].caption("🔄 Response translated")


# ─────────────────────────────────────────────────────────────────
# Chat Input
# ─────────────────────────────────────────────────────────────────

# Handle pre-filled query from sidebar buttons
pending = st.session_state.pop("pending_query", None)
user_input = st.chat_input("Ask your cyber law question... (any language)")

# Use pending query if available
if pending:
    user_input = pending

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    # Generate response
    with st.chat_message("assistant", avatar="⚖️"):
        with st.spinner("⚖️ Researching Indian cyber laws..."):
            try:
                lang = None if st.session_state.language == "auto" else st.session_state.language

                result = rag.query(
                    user_query=user_input,
                    top_k=6,
                    user_language=lang,
                    translate_response=True,
                    mode=st.session_state.mode,
                )

                answer = result["answer"]
                sources = result["sources"]

                # Display answer
                st.markdown(answer)

                # Display sources
                if sources:
                    with st.expander(f"📚 Legal Sources ({len(sources)} citations)", expanded=False):
                        for src in sources:
                            confidence_pct = int(src["score"] * 100)
                            st.markdown(f"""
                            <div class="source-card">
                                <span class="source-badge">{src['source']}</span>
                                <span class="source-badge">{src['section']}</span>
                                <strong>Relevance: {confidence_pct}%</strong><br>
                                <small style="color:#666;">{src['snippet']}</small>
                            </div>
                            """, unsafe_allow_html=True)

                # Metadata row
                lang_code = result["detected_language"]
                lang_name = SUPPORTED_LANGUAGES.get(lang_code, {}).get("name", "English")
                conf = result["confidence"]
                conf_colors = {"high": "🟢", "medium": "🟡", "low": "🔴", "none": "⚫", "error": "❌"}

                meta_cols = st.columns(4)
                meta_cols[0].caption(f"🌐 {lang_name}")
                meta_cols[1].caption(f"{conf_colors.get(conf, '⚪')} {conf.upper()} confidence")
                meta_cols[2].caption(f"📑 {result['chunks_retrieved']} docs")
                if result["translated"]:
                    meta_cols[3].caption("🔄 Translated")

                # Save to history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources,
                    "meta": {
                        "lang": lang_code,
                        "confidence": conf,
                        "chunks": result["chunks_retrieved"],
                        "translated": result["translated"],
                    }
                })

            except Exception as e:
                error_msg = f"❌ Error: {str(e)}\n\nPlease check your API keys and try again."
                st.error(error_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg,
                })


# ─────────────────────────────────────────────────────────────────
# PDF Upload (expandable)
# ─────────────────────────────────────────────────────────────────

with st.expander("📄 Add Custom Legal Document (PDF)", expanded=False):
    st.caption("Upload PDF files: IT Act amendments, court judgments, RBI/SEBI circulars, CERT-In advisories")

    col1, col2 = st.columns([2, 1])
    with col1:
        uploaded_file = st.file_uploader("Choose a PDF", type="pdf", key="pdf_uploader")
    with col2:
        pdf_source = st.text_input("Source Name", "Custom Document")
        pdf_category = st.selectbox("Category", [
            "legal_document", "case_law", "regulation",
            "circular", "policy", "guidelines"
        ])

    if uploaded_file and st.button("📥 Ingest PDF", type="primary"):
        import tempfile, shutil
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
            shutil.copyfileobj(uploaded_file, tmp)
            tmp_path = tmp.name

        with st.spinner("Processing PDF..."):
            try:
                added = rag.add_pdf_document(
                    tmp_path,
                    metadata={"source": pdf_source, "category": pdf_category, "jurisdiction": "India"}
                )
                os.unlink(tmp_path)
                st.success(f"✅ Added {added} document chunks from '{uploaded_file.name}'")
            except Exception as e:
                st.error(f"❌ Failed to process PDF: {e}")
