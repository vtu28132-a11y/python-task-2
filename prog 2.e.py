# Program to print Fibonacci series up to N terms

# Input from user
n = int(input("Enter the number of terms: "))

# Check if the number of terms is valid
if n <= 0:
    print("Please enter a positive integer.")
else:
    print("Fibonacci series:")
    a, b = 0, 1
    for i in range(n):
        print(a, end=' ')
        a, b = b, a + b
