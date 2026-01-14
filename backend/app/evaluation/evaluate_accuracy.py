from backend.app.pipeline.receipt_pipeline import process_receipt
from backend.app.evaluation.ground_truth import GROUND_TRUTH 

def evaluate_receipt(image_path: str):
    predicted = process_receipt(image_path)
    actual = GROUND_TRUTH.get(image_path)

    if not actual:
        print("No ground truth found")
        return 
    
    results = {}

    #store names accuracy
    results["store_name"] = (
        predicted.store_name == actual["store_name"]
    )

    results["total_amount"] =(
        predicted.total_amount == actual["total_amount"]
    ) 

    print("Evaluation Results:")
    for field, is_correct in results.items():
        print(f"{field}: {'Correct' if is_correct else 'Incorrect'}")

    accuracy_percent = (sum(results.values()) / len(results)) * 100
    print(f"Overall Accuracy: {accuracy_percent:.2f}%")


if __name__ == "__main__":
    evaluate_receipt("sample_recipt.jpg")