'''
consider a circular buffer containing numbers from 0 to n
when an element at position x is executed
x
x-1
x+1
Are also removed from the circular buffer
For circular behavior
if x = 0 then position n and 1 are considered neighbour
Example
input m = 4  n=10
output 120

input m = 4  n=20
output = 440
'''
def calculate_max_execution(m, n):
    total = sum(range(1, n + 1))
    return total * m - (m * (m - 1) * n // 2)


m = int(input())
n = int(input())

print(calculate_max_execution(m, n))