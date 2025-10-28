# Input from the user
num = int(input())

# Calculate square of the number
square = num * num

# Convert both to string for comparison
num_str = str(num)
square_str = str(square)

# Check if the square ends with the original number
if square_str.endswith(num_str):
    print("Automorphic")
else:
    print("Not Automorphic")
