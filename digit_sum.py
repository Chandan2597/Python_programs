def digit_sum(num):
    res = 0
    num2 = str(num)
    n = len(num2)

    for digit in num2:
        res += int(digit)

    return res

print(digit_sum(123))