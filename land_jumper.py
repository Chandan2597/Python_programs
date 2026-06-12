'''
A person owns a piece of land marked with numbered points startig from 0.
Standing at point 0, the person can jump 1, 2 or 3 steps ar a time and
wants to reach a target point N
Your task is to find the total number of distinct ways to reach point N 
from point 0.
Input format
A single integer N - the target point to reach
Output format
A single integer representing the total number of distinct ways to reach 
point N.
'''

def land_jumper(n):
    if n==0 or n==1:
        return 1
    if n==2:
        return 2
    
    dp = [0] * (n+1)
    dp[0] = 1
    dp[1] = 1
    dp[2] = 2
    
    for i in range(3, n+1):
        dp[i] = dp[i-1] + dp[i-2] + dp[i-3]

    return dp[n]

n=int(input())
print(land_jumper(n))