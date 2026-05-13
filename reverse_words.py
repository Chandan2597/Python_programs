def reverse(s):
    words = s.split()
    res = ""

    for word in reversed(words):
        res += word + " "

    res = res.strip()
    return res

print(reverse("Python is cool"))