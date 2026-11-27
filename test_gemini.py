
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Reply exactly: NexaMind AI connection successful!"
    )

    print("\nGemini response:")
    print(response.text)

except Exception as error:
    print("\nGemini connection error:")
    print(error)