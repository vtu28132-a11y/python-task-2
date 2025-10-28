# Read sides of the triangle from the user
a = int(input("Enter side a: "))
b = int(input("Enter side b: "))
c = int(input("Enter side c: "))

# Check for triangle validity using triangle inequality
if (a + b > c) and (a + c > b) and (b + c > a):
    if a == b == c:
        print("That's a equilateral triangle")
    elif a == b or b == c or a == c:
        print("That's a isosceles triangle")
    else:
        print("That's a scalene triangle")
else:
    print("Invalid triangle")
