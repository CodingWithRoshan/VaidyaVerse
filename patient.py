import os
import logging
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO)


def transcribe_with_groq(GROQ_API_KEY, audio_filepath, stt_model):

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY not found")

    if not audio_filepath:
        raise ValueError("Audio file is None")

    if not os.path.exists(audio_filepath):
        raise FileNotFoundError(f"{audio_filepath} not found")

    try:
        client = Groq(api_key=GROQ_API_KEY)

        with open(audio_filepath, "rb") as audio_file:
            transcription = client.audio.transcriptions.create(
                model=stt_model,
                file=audio_file
            )

        return transcription.text

    except Exception as e:
        logging.error(f"Transcription Error: {e}")
        return "Could not transcribe audio"
    