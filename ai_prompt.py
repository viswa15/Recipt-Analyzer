def build_prompt(ocr_text : str) -> str:
    return f"""
You are given OCR text extracted from a shopping receipt.

Task:
- Identify the store name
- Identify the FINAL total amount paid by the customer.
- Identify the transaction data.

Rules:
- Ignore item prices, discounts, subtotal and change.
- If a field is not found, return null

Return the result in this format only:
STORE_NAME=<text or null>
DATE=<YYYY-MM-DD or null>
TOTAL_AMOUNT=<number or null>

OCR Text:
{ocr_text}
"""