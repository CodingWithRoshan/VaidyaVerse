import os
import base64
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found")

client = Groq(api_key=GROQ_API_KEY)


#Doctor Brain
def doctor_brain(user_text, language_name):

    query = f"""
    You are VaidyaVerse AI Doctor.

    Patient said:
    {user_text}

    IMPORTANT INSTRUCTIONS:
    - Respond strictly in {language_name}.
    - Do NOT switch language.
    - Provide medically safe advice.
    - Keep answer concise.

    Doctor Response:
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": query}
        ]
    )

    return response.choices[0].message.content


# 🖼 Encode Image
def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


# 🔬 Analyse Image
def analyse_image_with_query(query, model, encoded_image):

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": query}
        ]
    )

    return response.choices[0].message.content
