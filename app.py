import os
import requests

from flask import Flask, render_template, request
from dotenv import load_dotenv
from pathlib import Path

app = Flask(__name__)

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Read college FAQ
faq_context = Path("data/faq.md").read_text(encoding="utf-8")

@app.route("/", methods=["GET", "POST"])
def home():

    question = ""
    answer = ""

    if request.method == "POST":

        question = request.form.get("question", "").strip()

        if question:

            url = (
                "https://generativelanguage.googleapis.com/v1beta/"
                "models/gemini-3.5-flash-lite:generateContent"
            )

            headers = {
                "Content-Type": "application/json",
                "x-goog-api-key": api_key
            }

            prompt = f"""
            You are a helpful college FAQ assistant.

            Answer using only the following college FAQ information.

            If the answer is not available, say:
            Please contact the college office.

            College FAQ:
            {faq_context}

            Student question:
            {question}
            """

            data = {
                "contents": [
                    {
                        "parts": [
                            {"text": prompt}
                        ]
                    }
                ]
            }

            try:
                response = requests.post(
                    url,
                    headers=headers,
                    json=data,
                    timeout=30
                )

                response.raise_for_status()

                result = response.json()

                answer = result["candidates"][0]["content"]["parts"][0]["text"]

            except (requests.RequestException, KeyError, IndexError):
                answer = "Sorry, something went wrong. Please try again."

    return render_template(
        "index.html",
        question=question,
        answer=answer
    )


if __name__ == "__main__":
    app.run(debug=True)