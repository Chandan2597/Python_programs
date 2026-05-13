# Write a Python program to check a triangle is equilateral, isosceles or scalene. Note : An equilateral triangle is a triangle in which all three sides are equal. A scalene triangle is a triangle that has three unequal sides. An isosceles triangle is a triangle with (at least) two equal sides.

# Outpur format:

# equilateral triangle isosceles triangle scalene triangle

a = int(input())
b = int(input())
c = int(input())

if a == b == c:
    print("Equilateral riangle")
elif a==b or b==c or c==a :
    print("Isosceles triangle")
else:
    print("Scalene triangle")