from backend.app.pipeline.receipt_pipeline import process_receipt

result = process_receipt("backend/app/assets/real_receipt.jpg")
print("final Receipt Output:")
print(result)
