def reverse_sentence(s):
    return " ".join(s.split()[::-1])

s = "I love Python"
res = reverse_sentence(s)
print(res)