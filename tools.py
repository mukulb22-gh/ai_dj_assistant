from crewai.tools import BaseTool
from groq import Groq
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# Load and validate API keys
groq_api_key = os.getenv("GROQ_API_KEY")
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not groq_api_key or not gemini_api_key:
    raise ValueError("Missing GROQ_API_KEY or GEMINI_API_KEY environment variable.")

# Initialize clients
groq_client = Groq(api_key=groq_api_key)
genai.configure(api_key=gemini_api_key)
gemini_model = genai.GenerativeModel("gemini-2.5-flash")

# ✅ Groq Tool
class GroqTool(BaseTool):
    def __init__(self):
        super().__init__(
            name="GroqTool",
            description="LLM-powered song sequencer"
        )

    def _run(self, input: str) -> str:
        response = groq_client.chat.completions.create(
            messages=[{"role": "user", "content": input}],
            model="groq/compound"
        )
        return response.choices[0].message.content

# ✅ Gemini Tool
class GeminiTool(BaseTool):
    def __init__(self):
        super().__init__(
            name="GeminiTool",
            description="Contextual enrichment tool"
        )

    def _run(self, input: str) -> str:
        response = gemini_model.generate_content(input)
        return response.text


# Wrap Gemini model in a callable for CrewAI
def gemini_llm(prompt: str) -> str:
    response = gemini_model.generate_content(prompt)
    return response.text