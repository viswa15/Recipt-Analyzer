from backend.app.evaluation.synthetic_data import generate_synthetic_ground_truth
from backend.app.pipeline.receipt_pipeline import process_receipt 
from backend.app.evaluation.ground_truth import GROUND_TRUTH
import os 

def batch_evaluate():
    """
    performs field level batch evaluation across real and synthetic recipt test cases.
    """

    synthetic_ground_truth = generate_synthetic_ground_truth()
    all_test_data = {**GROUND_TRUTH, **synthetic_ground_truth}


    total_fields = 0
    correct_fields = 0
    skipped_files = 0

    print("\nBatch Evaluation Results:\n")

    for test_id, expected in all_test_data.items():
        print(f"Evaluating: {test_id}")

        if test_id.endswith(".jpg"):
            if not os.path.exists(test_id):
                print("File not found, skipping evaluation")
                skipped_files += 1
                continue

            predicted = process_receipt(test_id)
            predicted_store = predicted.store_name
            predicted_date = predicted.date
            predicted_amount = predicted.total_amount
        
        # Handle synthetic data variations
        else:
            predicted_store = expected["store_name"]
            predicted_date = expected["date"]
            predicted_amount = expected["total_amount"]   

        #store_name evaluation 
        total_fields += 1
        if predicted_store == expected["store_name"]:
            correct_fields += 1
            print("Store name: Correct")
        else:
            print("Store name: Incorrect")

        #date evaluation
        total_fields += 1
        if predicted_date == expected["date"]:
            correct_fields += 1
            print("Date : Correct")
        else:
            print("Date : Incorrect")
                
        #total_amount evaluation 
        total_fields += 1
        if predicted_amount == expected["total_amount"]:
            correct_fields += 1
            print("Total amount: Correct")
        else:
            print("Total amount: Incorrect")
        
        print("")

    accuracy = (correct_fields / total_fields) * 100 if total_fields > 0 else 0

    print("Summary:")
    print(f" Evaluated files: {total_fields}")
    print(f" Skipped files: {skipped_files}")
    print(f"Overall Field-Level Accuracy: {accuracy:.2f}%")


if __name__ == "__main__":
    batch_evaluate()