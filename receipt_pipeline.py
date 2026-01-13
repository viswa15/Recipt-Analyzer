from PIL import Image
import pytesseract

from schema import Receipt
from ai_prompt import build_prompt
from ai_stub import ai_extract_fields


#explicit tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def process_receipt(image_path: str) -> Receipt:
    # 1. OCR
    image = Image.open(image_path)
    ocr_text = pytesseract.image_to_string(image)

    # 2. AI Prompt
    prompt = build_prompt(ocr_text)

    # 3. AI Extraction (stubbed)
    ai_response = ai_extract_fields(prompt)

    # 4. Parse AI output
    total_amount = None
    store_name = None
    date = None

    for line in ai_response.splitlines():
        if line.startswith("STORE_NAME="):
            store_name = line.split("=",1)[1]
        elif line.startswith("DATE="):
            date = line.split("=",1)[1]
        elif line.startswith("TOTAL_AMOUNT="):
            total_amount = float(line.split("=",1)[1])

    # 5. Build structured object
    receipt = Receipt(
        store_name = store_name,
        date = date,
        total_amount = total_amount
    )

    return receipt
