s=input("Enter a string : ")
for letter in s:
    print(letter)
    if letter=='a' or letter=='i':
        break
print("Out of the loop")