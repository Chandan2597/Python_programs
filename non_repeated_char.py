# First non repeated character
from collections import Counter

def first_non_repeated(s):
    freq = Counter(s)
    
    for ch in s:
        if freq[ch] == 1:
            return ch
    
    return None

s = "aabbccdeef"
print(first_non_repeated(s))