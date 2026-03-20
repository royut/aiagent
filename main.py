import os
from dotenv import load_dotenv
from google import genai


load_dotenv()
api_key = os.environ.get('GEMINI_API_KEY')
if not api_key:
    raise RuntimeError('API key not found')


def main():
    print("Hello from aiagent!")
    print(api_key)
    client = genai.Client(api_key=api_key)
    model = 'gemini-2.5-flash'
    prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    response = client.models.generate_content(
        model = model,
        contents = prompt,
    )
    print(response.text)


if __name__ == "__main__":
    main()