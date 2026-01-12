from schema import Recipt

#simulated AI output
ai_output = {
    "store_name" : "V Supermart",
    "date" : "2025-10-15",
    "total_amount" : 150.00
}

recipt = Recipt(**ai_output)
print("Validated Receipt Object:")
print(recipt)