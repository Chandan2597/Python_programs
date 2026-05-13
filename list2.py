#Write a Python program to filter the positive numbers from a list.

nums = eval(input())
new_nums = list(filter(lambda x: x >0, nums))
print(new_nums)