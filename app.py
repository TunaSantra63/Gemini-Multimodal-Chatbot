
import streamlit as st
from PIL import Image
from gemini_bot import get_gemini_response

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------
st.set_page_config(
    page_title="Gemini AI | Multimodal Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------
# CUSTOM CSS
# ---------------------------------
st.markdown("""
<style>

/* Main application */
.stApp {
    background: #0b1020;
    color: #f1f5f9;
}

/* Hide Streamlit branding */
#MainMenu, footer {
    visibility: hidden;
}

/* Header */
.main-header {
    text-align: center;
    padding: 25px 10px 20px 10px;
}

.main-header h1 {
    font-size: 42px;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -1px;
    margin-bottom: 8px;
}

.gradient-text {
    background: linear-gradient(90deg, #8b5cf6, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.main-header p {
    color: #94a3b8;
    font-size: 16px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263247;
}

.sidebar-title {
    font-size: 23px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 5px;
}

.sidebar-subtitle {
    color: #94a3b8;
    font-size: 13px;
}

/* Info cards */
.info-card {
    background: #172238;
    border: 1px solid #2b3b55;
    border-radius: 13px;
    padding: 15px;
    margin: 12px 0;
}

.info-card h4 {
    color: #a78bfa;
    font-size: 14px;
    margin: 0 0 8px 0;
}

.info-card p {
    color: #e2e8f0;
    font-size: 13px;
    margin: 0;
}

/* Chat container */
div[data-testid="stChatMessage"] {
    background: #141e31;
    border: 1px solid #26364f;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 14px;
}

/* Input box */
div[data-testid="stChatInput"] {
    border: 1px solid #475569;
    border-radius: 15px;
    background: #172238;
}

/* Buttons */
.stButton > button {
    border-radius: 10px;
    border: 1px solid #475569;
    background: #26364f;
    color: white;
    font-weight: 600;
    transition: 0.3s;
}

.stButton > button:hover {
    border-color: #8b5cf6;
    color: #c4b5fd;
}

/* File uploader */
div[data-testid="stFileUploader"] {
    background: #141e31;
    border: 1px dashed #64748b;
    border-radius: 14px;
    padding: 12px;
}

/* Footer */
.custom-footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    padding: 25px 0;
}

/* Small screen */
@media (max-width: 768px) {
    .main-header h1 {
        font-size: 29px;
    }
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# SESSION STATE
# ---------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------------------------
# SIDEBAR
# ---------------------------------
with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">🤖 Gemini AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">Your Intelligent AI Assistant</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    if st.button(
        "🗑️  Clear Conversation",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.markdown("### ⚙️ Model Settings")

    st.markdown("""
    <div class="info-card">
        <h4>🧠 AI MODEL</h4>
        <p>Gemini 2.5 Flash</p>
    </div>

    <div class="info-card">
        <h4>💬 CHAT MODE</h4>
        <p>Text Generation + Image Understanding</p>
    </div>

    <div class="info-card">
        <h4>⚡ PERFORMANCE</h4>
        <p>Fast AI-powered responses</p>
    </div>

    <div class="info-card">
        <h4>🔐 SECURITY</h4>
        <p>API key managed through environment variables</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.caption("🚀 Powered by Google Gemini API")
    st.caption("Built with Python and Streamlit")


# ---------------------------------
# MAIN HEADER
# ---------------------------------
st.markdown("""
<div class="main-header">
    <h1>✨ <span class="gradient-text">Gemini Multimodal</span> AI</h1>
    <p>Your intelligent assistant for conversations,
    image understanding and AI-powered answers.</p>
</div>
""", unsafe_allow_html=True)


# ---------------------------------
# FEATURE CARDS
# ---------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-card">
        <h4>💬 Smart Conversations</h4>
        <p>Ask questions and get intelligent AI responses.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h4>🖼️ Image Understanding</h4>
        <p>Upload images and ask questions about them.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <h4>⚡ AI Powered</h4>
        <p>Experience fast responses with Gemini AI.</p>
    </div>
    """, unsafe_allow_html=True)


st.markdown("---")


# ---------------------------------
# CHAT HISTORY
# ---------------------------------
st.markdown("### 💬 Your Conversation")

if not st.session_state.messages:

    st.markdown("""
    <div style="
        background:#141e31;
        border:1px solid #26364f;
        border-radius:18px;
        padding:35px 20px;
        text-align:center;
        margin:15px 0;
    ">
        <div style="font-size:45px;">🤖</div>
        <h3 style="color:#ffffff;">Hello! How can I help you?</h3>
        <p style="color:#94a3b8;">
            Start a conversation, ask a question,
            or upload an image to explore its contents.
        </p>
    </div>
    """, unsafe_allow_html=True)


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message.get("image") is not None:
            st.image(
                message["image"],
                caption="Uploaded image",
                width=350
            )

        st.markdown(message["content"])


# ---------------------------------
# IMAGE UPLOAD
# ---------------------------------
st.markdown("### 🖼️ Upload an Image")

uploaded_file = st.file_uploader(
    "Choose an image to analyze",
    type=["png", "jpg", "jpeg", "webp"],
    help="Upload an image and ask Gemini a question about it."
)

image = None

if uploaded_file is not None:

    try:
        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="✅ Image ready for analysis",
            width=350
        )

    except Exception:
        st.error("Unable to open this image. Please try another one.")


# ---------------------------------
# CHAT INPUT
# ---------------------------------
prompt = st.chat_input(
    "✨ Ask Gemini anything..."
)


if prompt:

    # Save user message
    user_message = {
        "role": "user",
        "content": prompt,
        "image": image
    }

    st.session_state.messages.append(user_message)

    # Show user message
    with st.chat_message("user"):

        st.markdown(prompt)

        if image is not None:
            st.image(image, width=350)


    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("🤖 Gemini is thinking..."):

            try:

                # Previous conversation history
                history = [
                    {
                        "role": item["role"],
                        "content": item["content"]
                    }
                    for item in st.session_state.messages[:-1]
                ]

                # Call Gemini backend
                answer = get_gemini_response(
                    prompt=prompt,
                    image=image,
                    chat_history=history
                )

                st.markdown(answer)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "image": None
                })

            except Exception as error:

                st.error(f"Something went wrong: {error}")


# ---------------------------------
# FOOTER
# ---------------------------------
st.markdown("""
<div class="custom-footer">
    Made with ❤️ using Python, Streamlit & Google Gemini AI
    <br>
    Multimodal Intelligence | Text + Image
</div>
""", unsafe_allow_html=True)
