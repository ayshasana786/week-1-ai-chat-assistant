from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Read API key from .env
api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini client
client = genai.Client(api_key=api_key)

print("=" * 50)
print("🤖 AI Chat Assistant")
print("Type 'exit' to quit")
print("=" * 50)

while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("AI: Goodbye! 👋")
        break

    if not user_input:
        print("Please enter a question.")
        continue

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_input
        )
        print("\nAI:", response.text)

    except Exception as e:
        print("Error:", e)