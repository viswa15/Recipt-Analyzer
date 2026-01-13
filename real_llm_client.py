import os
from openai import OpenAI 

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def extract_receipt_fields(prompt: str) -> str:
    """
    Sends OCR text to a real LLM and returns structured output
    """

    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = [
            {"role": "system", "content": "You extracted structured data from receipts."},
            {"role": "user", "content": prompt}
        ],
        temperature = 0
    )

    return response.choices[0].message.content.strip()