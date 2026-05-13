# Count the vowels and consonants in a string
def countcv(s):
    vowel_count = 0
    consonant_count = 0
    vowels = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}
    consonants = {'w', 'm', 'j', 'r', 'z', 'c', 'h', 'l', 'p', 'k', 's', 'b', 'y', 'n', 'f', 'q', 't', 'd', 'x', 'g',
                  'v', 'L', 'S', 'N', 'Q', 'F', 'B', 'R', 'Z', 'X', 'J', 'D', 'H', 'V', 'C', 'P', 'G', 'K', 'T', 'Y',
                  'M', 'W'}
    for char in s:
        if char in vowels:
            vowel_count += 1
        elif char in consonants:
            consonant_count += 1
    
    return vowel_count, consonant_count


print(countcv("Hello Python"))