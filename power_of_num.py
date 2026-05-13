# Power of a number
def power_of_num(base, exponent):
    result = 1
    for i in range(exponent):
        result *= base
    return result

print(power_of_num(3,3))