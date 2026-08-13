import os

from dotenv import load_dotenv
import google.generativeai as genai


load_dotenv()


api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY is not set."
    )


genai.configure(
    api_key=api_key
)


model = genai.GenerativeModel(
    "gemini-2.0-flash"
)


def generate_answer(prompt):

    response = model.generate_content(
        prompt
    )

    return response.text