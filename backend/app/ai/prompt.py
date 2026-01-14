def build_prompt(ocr_text : str) -> str:
    return f"""
You are given OCR text extracted from a shopping receipt.

Extract the following leads
- store_name
- date (YYYY-MM-DD)
- total_amount

Rules:
- Ignore item prices, discounts, subtotal and change.
- If a field is not found, return null

Return only valid JSON  in this exact format:

{{
    store_name=<text or null>
    date=<YYYY-MM-DD or null>
    total_amount=<number or null>
}}

OCR Text:
{ocr_text}
"""