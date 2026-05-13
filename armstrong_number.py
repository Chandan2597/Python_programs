# Check for Armstrong number
def is_armstrong(num):

    res = 0
    num2 = str(num)
    n = len(num2)

    for digit in num2:
        res += int(digit)**n
    
    if res == num:
        return True
    else:
        return False
    
print(is_armstrong(153))