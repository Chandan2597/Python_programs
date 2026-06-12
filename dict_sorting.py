n = int(input())

if n > 1000:
    print("Length is high")
else:
    data = []
    for _ in range(n):
        key, value = input().split()
        value = int(value)
        data.append((key, value))

    data.sort(key = lambda x : (x[1], x[0]))
    for key, value in data:
        print(key, value, end=" ")
