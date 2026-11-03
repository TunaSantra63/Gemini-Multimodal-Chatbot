
import os
from io import BytesIO

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key from .env
load_dotenv()


def get_api_key():
    """Read the Gemini API key."""
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY not found. Please check your .env file."
        )

    return api_key


def create_gemini_client():
    """Create the Gemini API client."""
    return genai.Client(api_key=get_api_key())


def build_conversation(prompt, chat_history):
    """Prepare previous messages and the current question."""
    conversation = []

    for message in chat_history:
        role = "user" if message["role"] == "user" else "model"

        conversation.append(
            types.Content(
                role=role,
                parts=[
                    types.Part.from_text(text=message["content"])
                ],
            )
        )

    conversation.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=prompt)],
        )
    )

    return conversation


def get_gemini_response(prompt, image=None, chat_history=None):
    """Get a Gemini response for text or text plus an image."""

    if not prompt or not prompt.strip():
        raise ValueError("Please enter a message.")

    if chat_history is None:
        chat_history = []

    client = create_gemini_client()
    contents = build_conversation(prompt, chat_history)

    # Attach the uploaded image to the latest user message.
    if image is not None:
        image_buffer = BytesIO()
        image.convert("RGB").save(
            image_buffer,
            format="JPEG",
            quality=90,
        )

        image_part = types.Part.from_bytes(
            data=image_buffer.getvalue(),
            mime_type="image/jpeg",
        )

        contents[-1].parts.append(image_part)

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a helpful, beginner-friendly AI assistant. "
                "Answer clearly and accurately. When an image is "
                "provided, describe what is visible and explain "
                "uncertainty when necessary."
            ),
            temperature=0.7,
            max_output_tokens=2048,
        ),
    )

    if not response.text:
        return "Gemini did not return a text response. Please try again."

    return response.text


def test_text_chat():
    """Test the chatbot using the terminal."""
    question = input("Ask Gemini: ")
    answer = get_gemini_response(question)
    print("\nGemini:", answer)


if __name__ == "__main__":
    test_text_chat()
