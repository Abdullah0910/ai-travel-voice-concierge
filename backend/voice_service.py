import os

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

if not ELEVENLABS_API_KEY:
    raise RuntimeError(
        "ELEVENLABS_API_KEY is missing from backend/.env"
    )

client = ElevenLabs(
    api_key=ELEVENLABS_API_KEY
)


def text_to_speech(text: str) -> bytes:
    if not text or not text.strip():
        raise ValueError("Text cannot be empty.")

    print("Calling ElevenLabs TTS...")
    print("API key loaded:", bool(ELEVENLABS_API_KEY))
    print("API key length:", len(ELEVENLABS_API_KEY))

    audio = client.text_to_speech.convert(
        text=text,
        voice_id="JBFqnCBsd6RMkjVDRZzb",
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_128",
    )

    audio_bytes = b"".join(audio)

    print("Audio generated:", len(audio_bytes), "bytes")

    return audio_bytes