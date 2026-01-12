def build_prompt(ocr_text : str) -> str:
    return f"""
You are given OCR text extracted from a shopping receipt.

Task:
- Identify the store name
- Identify the FINAL total amount paid by the customer.
- Ignore item prices, discounts, subtotals, and change.

Return the result in this format only:
STORE_NAME=<text or null>
TOTAL_AMOUNT=<number or null>

OCR Text:
{ocr_text}
"""