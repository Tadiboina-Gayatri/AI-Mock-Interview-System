
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.8-flash"
)


def transcribe_audio(audio_bytes):

    audio_part = types.Part.from_bytes(
        data=audio_bytes,
        mime_type="audio/wav"
    )

    response = client.models.generate_content(
        model=MODEL,
        contents=[
            "Transcribe this audio accurately into English. Return only the spoken words.",
            audio_part
        ]
    )

    if not response.text:
        raise ValueError("No text was returned from the audio.")

    return response.text.strip()
