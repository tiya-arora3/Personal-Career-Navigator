import os
from dotenv import load_dotenv

load_dotenv()  # Loads .env file
print("✅ .env loaded!")

openai_key = os.getenv("OPENAI_API_KEY")
firecrawl_key = os.getenv("FIRECRAWL_API_KEY")

print("OpenAI:", openai_key[:10] + "..." if openai_key else "❌ MISSING")
print("Firecrawl:", firecrawl_key[:10] + "..." if firecrawl_key else "❌ MISSING")
