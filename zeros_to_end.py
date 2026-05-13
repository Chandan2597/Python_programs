arr = list(map(int, input("Enter elements separated by space: ").split()))
# Move all zeros to the end of the array
arr = [x for x in arr if x!= 0] + [0] * arr.count(0)
print(arr)