# Find the longest substring

def longest_substring(text):
    longest = ""
    current = ""

    for i in range(len(text)):
        char = text[i]

        if char not in current:
            current += char
        else:
            if len(current) > len(longest):
                longest = current
            current = char

    if len(current) > len(longest):
            longest = current

    return longest

text = "abcabcbbabcdefg"
print(longest_substring(text))