import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Gemini API URL
url = (
    "https://generativelanguage.googleapis.com/v1beta/"
    "models/gemini-3.5-flash-lite:generateContent"
)

# Prepare request
headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": api_key
}

data = {
    "contents": [
        {
            "parts": [
                {"text": "Explain Artficial Intelligence in simple words with an example."}
            ]
        }
    ]
}

# Send request
response = requests.post(
    url,
    headers=headers,
    json=data
)

# Display response
if response.status_code == 200:
    result = response.json()
    answer = result["candidates"][0]["content"]["parts"][0]["text"]
    print("Gemini:", answer)
else:
    print("Error:", response.status_code)
    print(response.text)