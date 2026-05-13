# Convert numbers to words

def num_to_words(num):
    num = int(num)
    if num == 0:
        return "zero"
    
    units = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    thousands = ["", "thousand"]

    words = ""

    if num > 999:
        words += units[num // 1000] + " " + thousands[1] + " "
        num %= 1000

    if num > 99:
        words += units[num // 100] + " hundred "
        num %= 100
    if num > 19:
        words += tens[num // 10] + " "
        num %= 10
    if num > 0:
        if num >9:
            words += teens[num - 10] + " "
        else:
            words += units[num] + " "
    
    return words.strip()
        
print(num_to_words(2222))
