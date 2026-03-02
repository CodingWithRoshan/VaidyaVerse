import os
import re
import gradio as gr
from dotenv import load_dotenv
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

from brain_vaidyaverse import encode_image, analyse_image_with_query
from patient import transcribe_with_groq
from vaidyaverse_reply import text_to_speech_with_gtts

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# Detect language
def detect_language(text):
    if re.search(r'[\u0900-\u097F]', text):
        return "hi"
    return "en"


# Convert Urdu script → Hindi script
def convert_urdu_to_hindi(text):
    if re.search(r'[\u0600-\u06FF]', text):
        try:
            return transliterate(text, sanscript.URDU, sanscript.DEVANAGARI)
        except:
            return text
    return text


def process_inputs(audio_filepath, image_filepath):

    # Speech to Text
    speech_to_text_output = transcribe_with_groq(
        GROQ_API_KEY=GROQ_API_KEY,
        audio_filepath=audio_filepath,
        stt_model="whisper-large-v3"
    )

    # Convert Urdu → Hindi if detected
    speech_to_text_output = convert_urdu_to_hindi(speech_to_text_output)

    detected_language = detect_language(speech_to_text_output)

    # Language-specific prompt
    if detected_language == "hi":
        system_prompt = """आप एक अनुभवी डॉक्टर की तरह जवाब दें।
समस्या का चिकित्सीय विश्लेषण करें।
सरल हिंदी में अधिकतम दो वाक्यों में उत्तर दें।
सीधे शुरू करें।"""
    else:
        system_prompt = """You are a professional doctor.
Analyze the issue medically.
Respond concisely in maximum two sentences.
Start immediately."""

    if image_filepath:
        encoded_image = encode_image(image_filepath)

        doctor_response = analyse_image_with_query(
            query=system_prompt + " " + speech_to_text_output,
            model="openai/gpt-oss-120b",
            encoded_image=encoded_image
        )
    else:
        doctor_response = "Please provide an image for proper medical analysis."

    audio_output_path = text_to_speech_with_gtts(
        doctor_response,
        output_filepath="final.mp3",
        language=detected_language
    )

    return speech_to_text_output, doctor_response, audio_output_path


iface = gr.Interface(
    fn=process_inputs,
    inputs=[
        gr.Audio(sources=["microphone"], type="filepath"),
        gr.Image(type="filepath")
    ],
    outputs=[
        gr.Textbox(label="Speech to Text"),
        gr.Textbox(label="Doctor Response"),
        gr.Audio(label="Doctor Voice")
    ],
    title="VaidyaVerse - AI Doctor"
)

iface.launch(debug=True)