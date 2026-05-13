num=int(input("Enter a number: "))
sum=0
while(num!=0):
    temp=num%10
    sum=sum+int(temp)
    num=num/10
print("The sum of the digits of the given number is: " ,sum)