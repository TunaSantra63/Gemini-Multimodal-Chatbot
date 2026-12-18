
import streamlit as st
from PIL import Image
from gemini_bot import get_gemini_response

# PAGE CONFIG
st.set_page_config(
    page_title="Gemini AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background: #080d1a;
    color: #ffffff;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #101a30;
}

/* Main heading */
h1, h2, h3, p, label {
    color: #f8fafc !important;
}

.header {
    text-align: center;
    padding: 20px;
}

.header h1 {
    font-size: 38px;
    font-weight: 800;
    background: linear-gradient(90deg, #a78bfa, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Chat messages */
div[data-testid="stChatMessage"] {
    background: #14213a;
    border: 1px solid #334766;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Chat input container */
div[data-testid="stChatInput"] {
    background: #172640 !important;
    border: 2px solid #64748b !important;
    border-radius: 14px !important;
}

/* Typed chat text */
div[data-testid="stChatInput"] textarea {
    color: #ffffff !important;
    background: #172640 !important;
    caret-color: #38bdf8 !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Placeholder */
div[data-testid="stChatInput"] textarea::placeholder {
    color: #cbd5e1 !important;
    opacity: 1 !important;
}

/* Input focus */
div[data-testid="stChatInput"]:focus-within {
    border-color: #38bdf8 !important;
}

/* Other text inputs */
.stTextInput input {
    background: #172640 !important;
    color: white !important;
}

/* Buttons */
.stButton button {
    background: #263b5c !important;
    color: white !important;
    border: 1px solid #64748b !important;
    border-radius: 10px;
}

.stButton button:hover {
    background: #4c3b91 !important;
    border-color: #a78bfa !important;
}

/* File uploader */
div[data-testid="stFileUploader"] {
    background: #14213a;
    border: 1px dashed #64748b;
    padding: 12px;
    border-radius: 12px;
}

/* Footer */
.footer {
    text-align: center;
    color: #94a3b8;
    padding: 20px;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)


# SESSION STATE
if "messages" not in st.session_state:
    st.session_state.messages = []


# SIDEBAR
with st.sidebar:

    st.title("🤖 Gemini AI")
    st.caption("Your Intelligent Assistant")

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.subheader("⚙️ Model Information")

    st.info("🧠 Model: Gemini 2.5 Flash")
    st.info("💬 Mode: Text + Image")
    st.info("⚡ Fast AI Responses")
    st.info("🔐 Secure API Configuration")


# HEADER
st.markdown("""
<div class="header">
    <h1>✨ Gemini Multimodal AI</h1>
    <p>Your intelligent assistant for text and image understanding.</p>
</div>
""", unsafe_allow_html=True)


# FEATURE CARDS
c1, c2, c3 = st.columns(3)

with c1:
    st.info("💬 Smart Conversations")

with c2:
    st.info("🖼️ Image Understanding")

with c3:
    st.info("⚡ AI Powered")


st.markdown("---")
st.subheader("💬 Your Conversation")


# CHAT HISTORY
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        if msg.get("image") is not None:
            st.image(msg["image"], width=300)

        st.markdown(msg["content"])


# IMAGE UPLOAD
st.subheader("🖼️ Upload Image")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["png", "jpg", "jpeg", "webp"]
)

image = None

if uploaded_file:
    try:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption="Image ready", width=300)
    except Exception:
        st.error("Invalid image file.")


# CHAT INPUT
prompt = st.chat_input("✨ Ask Gemini anything...")


if prompt:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt,
        "image": image
    })

    with st.chat_message("user"):
        st.markdown(prompt)
        if image:
            st.image(image, width=300)

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("🤖 Gemini is thinking..."):

            try:

                history = [
                    {
                        "role": msg["role"],
                        "content": msg["content"]
                    }
                    for msg in st.session_state.messages[:-1]
                ]

                answer = get_gemini_response(
                    prompt=prompt,
                    image=image,
                    chat_history=history
                )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "image": None
                })

            except Exception as e:
                st.error(f"Error: {e}")


# FOOTER
st.markdown("""
<div class="footer">
    Made with ❤️ using Python, Streamlit & Google Gemini AI
</div>
""", unsafe_allow_html=True)
