import os
import json
import re
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# 🔥 Fix ₹ → 8 problem
def fix_amount(amount):
    try:
        amount = float(amount)
        if amount > 200:
            amount = float(str(amount)[1:])
        return round(amount, 2)
    except:
        return amount


# 🔥 SAFE JSON EXTRACTOR
def extract_json(text):
    matches = re.findall(r'\{.*?\}', text, re.DOTALL)
    for match in matches:
        try:
            return json.loads(match)
        except:
            continue
    return {"error": "Could not parse JSON"}


def extract_anything(text):
    prompt = f"""
Extract structured data from this OCR text.

Return ONLY JSON (no explanation).

If earnings → return:
{{
  "entries": [
    {{
      "restaurant": "name",
      "amount": number,
      "time": "time"
    }}
  ]
}}

If other data → return appropriate structure.

OCR TEXT:
{text}
"""

    response = client.chat.completions.create(
        model="meta-llama/llama-3-8b-instruct",
        messages=[
            {"role": "system", "content": "You extract structured data from OCR."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    content = response.choices[0].message.content

    # 🔥 SAFE JSON parsing
    data = extract_json(content)

    # 🔥 Fix ₹ issue
    if "entries" in data:
        for entry in data["entries"]:
            if "amount" in entry:
                entry["amount"] = fix_amount(entry["amount"])

    return data