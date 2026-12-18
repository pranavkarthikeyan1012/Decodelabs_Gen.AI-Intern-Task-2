import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = os.getenv(
	"GEMINI_MODEL",
	"gemini-3.5-flash-lite"
)

if not API_KEY:
	raise ValueError(
		"GEMINI_API_KEY not found. Check your .env file."
	)

client = genai.Client(api_key=API_KEY)