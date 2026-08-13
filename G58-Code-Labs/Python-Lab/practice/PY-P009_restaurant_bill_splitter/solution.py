# Store the original restaurant bill.
bill = 800

# Store the tax percentage.
tax_rate = 0.05

# Store the tip percentage.
tip_rate = 0.10

# Store the number of people splitting the bill.
people = 4

# Calculate the tax amount.
tax = bill * tax_rate

# Calculate the tip amount.
tip = bill * tip_rate

# Calculate the final bill.
final_bill = bill + tax + tip

# Calculate each person's share.
share = final_bill / people

# Display the results.
print("Tax:", tax)
print("Tip:", tip)
print("Final bill:", final_bill)
print("Each person pays:", share)

"""
Example

Input
Bill: 800
Tax: 5%
Tip: 10%
People: 4

Output
Tax: 40.0
Tip: 80.0
Final bill: 920.0
Each person pays: 230.0
"""