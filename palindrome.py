# Find whether a string is palindrome or not
def palindrome(s):
    s = s.lower()
    if s == s[::-1]:
        return True
    else:
        return False
    

'''
# Different method

def is_palindrome(s):
    left = 0
    right = len(s) - 1
    while left<right:
        if s[left] != s[right]:
            return 0
        return 1
'''