# Read the principal amount.
principal = float(input("Enter the principal amount: "))

# Read the annual interest rate.
rate = float(input("Enter the rate of interest: "))

# Read the time in years.
time = float(input("Enter the time (in years): "))

# Calculate the simple interest.
simple_interest = (principal * rate * time) / 100

# Display the simple interest.
print("Simple Interest:", simple_interest)

"""
Example

Input
10000
5
2

Output
Simple Interest: 1000.0
"""