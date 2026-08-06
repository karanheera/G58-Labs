# Import the math module to use the value of pi.
import math

# Read the radius from the user.
radius = float(input("Enter the radius: "))

# Calculate the area of the circle.
area = math.pi * (radius ** 2)

# Calculate the circumference of the circle.
circumference = 2 * math.pi * radius

# Display the area.
print("Area:", area)

# Display the circumference.
print("Circumference:", circumference)

"""
Example

Input
7

Output
Area: 153.93804002589985
Circumference: 43.982297150257104
"""