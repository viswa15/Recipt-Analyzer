def generate_synthetic_ground_truth():
    """
    
    Generates synthetic variations of ground truth
    This simulates scales without requiring new images

    """
    synthetic_data = {
        "sample_receipt_variant_1": {
            "store_name": "V Supermart",
            "total_amount": 150.0
        },
        "sample_receipt_variant_2": {
            "store_name": "V Super Mart",  # spacing variation
            "total_amount": 150.0
        },
        "sample_receipt_variant_3": {
            "store_name": "V SUPERMART",   # casing variation
            "total_amount": 150.0
        },
        "sample_receipt_variant_4": {
            "store_name": "V Supermart",
            "total_amount": 149.99         # rounding edge case
        },
        "sample_receipt_variant_5": {
            "store_name": "V Supermart",
            "total_amount": 150.01         # rounding edge case
        }
    }

    return synthetic_data