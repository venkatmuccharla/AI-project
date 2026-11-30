
import os
from dotenv import load_dotenv

load_dotenv()

if os.getenv("OPENAI_API_KEY"):
    print("OpenAi key loaded.")
else:
    print("OpenAi key is missing.")
