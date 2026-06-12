# Write a python program to find the most frequently occuring prime factor
n = input()
num = [int(x.strip()) for x in n.split(',')]

factors = []

for i in num:
    temp = i
    d = 2

    while temp > 1:
        if temp % d == 0:
            factors.append(d)
            temp = temp // d
        else:
            d = d + 1
if factors:
    frequency = max(set(factors), key = factors.count)
    print(frequency)
else:
    print("Invalid input")