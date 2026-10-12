from google import genai
from dotenv import load_dotenv
import os
from gtts import gTTS
import io


# loading the enviorment variable
load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

# initializing a client
client = genai.Client(api_key= my_api_key)



# note generator

def note_generator(images):

    prompt = """Summarize the picture in note formate in language Bangla at max 100 words
    make sure to add necessary markdown to differentiate different section"""

    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = [images, prompt]
    )

    return response.text



# Audio Generator

def audio_transcription(text):
    speech = gTTS(text, lang='bn', slow= False)

    audio_buffer = io.BytesIO()

    speech.write_to_fp(audio_buffer)

    return (audio_buffer)



# Quize Generator

def quiz_generator(image, difficulty):

    prompt = f"Generate 3 quizes based on the {difficulty}. Make sure to add markdown to differentiate the options. add correct answer too, after the quiz"

    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = [image, prompt]
    )

    return response.text