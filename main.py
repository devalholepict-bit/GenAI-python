from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
messages = []
while True :
    user_input = input("Enter your prompt: =>")

    messages.append({
        "role": "user",
        "content": user_input
    })
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=list(map(lambda message: message["role"]+":"+message["content"], messages))
    )
    print(response.text)
    messages.append({
        "role": "ai",
        "content": response.text,
    })