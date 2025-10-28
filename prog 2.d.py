import math

# Read input
start = int(input("Enter the starting number of the range: "))
end = int(input("Enter the ending number of the range: "))

# Check if the input is within the allowed range
if 2 <= start <= end <= 7919:
    count = 0
    for num in range(start, end + 1):
        if num < 2:
            continue  # Skip numbers less than 2
        is_prime = True
        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            count += 1
    print("Number of prime numbers between", start, "and", end, ":", count)
else:
    print("Invalid input! Please ensure 2 <= start <= end <= 7919.")
