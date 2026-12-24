# Simple Bill Calculator
# This program asks for an item's price and quantity, then calculates the total.

print("================================")
print("       SIMPLE BILL CALCULATOR")
print("================================")

# Get information from the user
price = float(input("Enter the price of one item: "))
quantity = int(input("Enter the quantity you want: "))

# Calculate the total bill
total = price * quantity

# Display a neat bill summary
print("\n----------- BILL SUMMARY -----------")
print(f"Price per item: {price:.2f}")
print(f"Quantity:       {quantity}")
print("------------------------------------")
print(f"TOTAL:          {total:.2f}")
print("------------------------------------")
print("Thank you!")
