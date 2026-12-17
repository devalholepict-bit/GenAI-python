from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
while True :
    user_input = input("Enter your prompt: =>")

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_input
    )
    print(response.text)