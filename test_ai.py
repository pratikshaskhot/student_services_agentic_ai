
import os
from dotenv import load_dotenv
from google import genai


def main():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API Key is missing! Check your .env file.")

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents="Explain Agentic AI in very simple words."
    )

    print(response.text)


if __name__ == "__main__":
    main()
