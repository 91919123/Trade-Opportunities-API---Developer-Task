
import os
from dotenv import load_dotenv 
from openai import OpenAI

load_dotenv()  
def analyze_sector(sector: str, market_data: str) -> str:
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set")

    client = OpenAI(api_key=api_key)  

    prompt = f"""
You are a market analyst.

Analyze the Indian {sector} sector using the data below.

{market_data}

Return a structured MARKDOWN report with:
- Current Trends
- Trade Opportunities
- Risks
- Short-Term Outlook
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You generate professional market reports"},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
