from google import genai
import os
API_KEY="AIzaSyBI5AB1OMT9Ut_ycyQ5R7R8Dc6g6X9kejQ"
client = genai.Client(api_key=API_KEY)
print("AI Job Assistant - First Agent Test")
print("=" * 50)
user_input = "I am Soumyadip from Kolkata. I know basic Python. I want to became a Python backend developer."
prompt = f"""
You are a helpful career coach and AI Job Assistant.
The user said: "{user_input}"

Give a short, encouraging, and practical response.
Suggest 2-3 small actions they can take this week to move closer to getting a job.
Keep it friendly and realistic.
"""

# Call Gemini
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print("\n AI Agent Response:")
print(response.text)
print("\n" + "=" * 50)
print(" First AI Agent test completed successfully!")