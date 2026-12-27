items = {"tea": 10, "coffee": 15, "samosa": 12}
total = 0
for name, price in items.items():
    qty = int(input(f"How many {name}? "))
    total += qty * price
print("Total bill: Rs", total)
