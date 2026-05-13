#Write a Python program to test whether all numbers of a list is greater than a certain number.

num = eval(input())
n = int(input())
print(all(x > n for x in num))