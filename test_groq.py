import os
from dotenv import load_dotenv
from groq import Groq

print("Starting...")

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

print("API Key Found:", api_key is not None)

if api_key:
    print("First 10 characters:", api_key[:10])

client = Groq(api_key=api_key)

print("Sending request...")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": "Say hello in one sentence."
        }
    ]
)

print("Response received!")
print(response.choices[0].message.content)