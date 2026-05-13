# Find most frequent character in a string

def most_frequent(s):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    result = max(freq, key=freq.get)
    return result, freq[result]


print(most_frequent("geeksforgeeks"))