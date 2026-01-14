from backend.app.models.receipt import Receipt

#simulated AI output
ai_output = {
    "store_name" : "V Supermart",
    "date" : "2025-10-15",
    "total_amount" : 150.00
}

recipt = Receipt(**ai_output)
print("Validated Receipt Object:")
print(recipt)