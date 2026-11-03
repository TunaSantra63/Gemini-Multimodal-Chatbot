
import streamlit as st
from PIL import Image
from gemini_bot import get_gemini_response

# Configure the Streamlit page
st.set_page_config(
    page_title="Gemini Multimodal Chatbot",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 Gemini Multimodal Chatbot")
st.caption(
    "Ask questions using text or upload an image and ask Gemini about it."
)

# Sidebar controls
with st.sidebar:
    st.header("Chat Controls")

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.write("**Model:** `gemini-2.5-flash`")
    st.write("**Modes:** Text + Image")
    st.info("Your API key is stored in the .env file.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("image") is not None:
            st.image(
                message["image"],
                caption="Uploaded image",
                width=320,
            )

        st.markdown(message["content"])

# Image upload option
uploaded_file = st.file_uploader(
    "Optional: Upload an image",
    type=["png", "jpg", "jpeg", "webp"],
    help="Upload an image, then type your question below.",
)

if uploaded_file is not None:
    try:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(
            image,
            caption="Image ready for Gemini",
            width=360,
        )
    except Exception:
        image = None
        st.error("Unable to open this image. Please upload another one.")
else:
    image = None

# Chat input
prompt = st.chat_input(
    "Type your message or ask a question about the image..."
)

if prompt:
    # Store the user's message
    user_message = {
        "role": "user",
        "content": prompt,
        "image": image,
    }

    st.session_state.messages.append(user_message)

    # Display the current user message
    with st.chat_message("user"):
        st.markdown(prompt)

        if image is not None:
            st.image(image, width=320)

    # Generate the assistant response
    with st.chat_message("assistant"):
        with st.spinner("Gemini is thinking..."):
            try:
                # Use previous text messages as conversation history.
                history = [
                    {
                        "role": item["role"],
                        "content": item["content"],
                    }
                    for item in st.session_state.messages[:-1]
                ]

                answer = get_gemini_response(
                    prompt=prompt,
                    image=image,
                    chat_history=history,
                )

                st.markdown(answer)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "image": None,
                    }
                )

            except Exception as error:
                st.error(
                    f"Something went wrong: {error}"
                )
