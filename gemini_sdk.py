import os

from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing!")

client = genai.Client(api_key=api_key)
chat = client.chats.create(model="gemini-3.8-flash")

print("\n" + "=" * 70)
print("             PYTHON AI CHATBOT")
print("=" * 70)

name = input("\nEnter your name: ").strip()
print(f"\nWelcome {name}!")
print("Ask me anything. Type 'exit' to quit.")

try:
    while True:
        question = input(f"\n{name}: ").strip()

        if question.lower() == "exit":
            print("\nThank you for using the chatbot!")
            break

        if not question:
            continue

        try:
            response = chat.send_message(question)
            print("\nAI:")
            print(response.text)
        except Exception as error:
            print(f"\nAI Error: {error}")
finally:
    client.close()
