import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

for m in ["gemini-2.5-flash", "gemini-2.0-flash", "gemini-2.0-flash-lite"]:
    try:
        r = client.models.generate_content(model=m, contents="Say hi")
        print("WORKING MODEL:", m, "->", r.text.strip())
        break
    except Exception as e:
        print("FAILED:", m, "->", e)
