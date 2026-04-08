import os
from google import genai

API_KEY = "AIzaSyBI5AB1OMT9Ut_ycyQ5R7R8Dc6g6X9kejQ"

client = genai.Client(api_key=API_KEY)

print("✅ Successfully connected to new Google GenAI SDK!")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Hello! I am a complete beginner from Kolkata learning to code from scratch. "
             "Give me a short, encouraging message."
)

print("\n🤖 Gemini's response:")
print(response.text)