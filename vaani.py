from google import genai
from dotenv import load_dotenv
import os

# Load secret key from .env file
load_dotenv()
# Connect to free Gemini
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Send first Hindi message
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Namaste! Aap kaun ho?"
)

# Print the reply
print(response.text)