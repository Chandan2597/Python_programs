n = int(input("Enter the number of lines: "))
alph = 65

for i in range(1, n+1):
    for j in range(n-i):
        print(" ", end="")
    
    for k in range(1, 2*i):
        print(chr(alph), end="")
        alph += 1
    print()
    alph = 65