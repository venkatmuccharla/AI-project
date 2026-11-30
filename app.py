
import os
from dotenv import load_dotenv

load_dotenv()

if os.getenv("OPENAI_API_KEY"):
    print("Groq key loaded.")
else:
    print("Groq key is missing.")
