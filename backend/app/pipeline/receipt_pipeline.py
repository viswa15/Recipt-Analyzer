from PIL import Image
import pytesseract
import json 


from backend.app.models.receipt import Receipt
from backend.app.ai.prompt import build_prompt
from backend.app.ai.llm_client import extract_receipt_fields



#explicit tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def process_receipt(image_path: str) -> Receipt:
    # 1. OCR
    image = Image.open(image_path)
    ocr_text = pytesseract.image_to_string(image)
    # print("OCR TEXT:", ocr_text)

    # 2. AI Prompt
    prompt = build_prompt(ocr_text)

    # 3. AI Extraction (stubbed)
    ai_response = extract_receipt_fields(prompt)

    print("\nRAW AI RESPONSE:")
    print(ai_response)
    print("-" * 50)


    # 4. Parse AI output
    data = json.loads(ai_response)

    # 5. Build structured object
    receipt = Receipt(
        store_name = data.get("store_name"),
        date = data.get("date"),
        total_amount = data.get("total_amount")
    )

    return receipt
