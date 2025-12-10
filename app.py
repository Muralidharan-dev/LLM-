import os
from dotenv import load_dotenv
from google import genai


load_dotenv()
# print(os.getenv("GEMINI_API"))
# Initialize the client with your API key
client = genai.Client(api_key=os.getenv("GEMINI_API"))

# Generate content
response =client.models.generate_content(
    model="gemini-2.5-flash",
     contents="Explain how AI works in a few words"
)

# Print the generated text
print(response.text)

