# Convert base of a number

def base_conversion(num, base):
    if base < 2 or base > 36:
        raise ValueError("Base must be between 2 and 36")
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    res = ""

    while num >0:
        res = digits[num%base] + res
        num //= base

    return res

print(base_conversion(255, 16))