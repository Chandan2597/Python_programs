# Remove duplicates while preserving order
def remove_duplicates(lst):
    a = set(lst)
    return list(a)

lst = [1,2,3,2,4,1]
print(remove_duplicates(lst))