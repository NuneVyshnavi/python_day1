#Check whether a number is perfect or not.
n=int(input())
temp=n
sum=0
for i in range(1,temp):
    if temp%i==0:
        sum+=i
if n==sum:
    print(f"{n} is perfect")
else:
    print(f"{n} is not perfect")

#Palindrome Numbers in the range of (100,200) and add into a list
palindrome_numbers=[]
for i in range(100,200):
    temp=i
    rev=0
    while temp>0:
        digit=temp%10
        rev=rev*10+digit
        temp//=10
    if rev==i:
        palindrome_numbers+=[i]
print(palindrome_numbers)

#Check whether a number is factorial or not using recursion.
def factorial(n):
    if n<=1:
        return 1
    else:
        return n*factorial(n-1)
n=int(input())
print(factorial(n))

#Write a program for fibonacci series using using Recursion.
def fibonacci(n):
    if n==0:
        return 0
    if n==1:
        return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)
for i in range(6):
    print(fibonacci(i), end=" ")

#Check whether a number is Neon or not.
n=int(input())
temp=n
sum=0
square=temp*temp
while square>0:
    digit=square%10
    sum+=digit
    square//=10
if sum==n:
    print(f"{n} is Neon Number")
else:
    print(f"{n} is Not Neon Number")

#Neon Numbers in the range of (1 to 500) and add it into a list and also print the count.
list=[]
count=0
for i in range(1,500):
    temp=i
    sum=0
    square=temp*temp
    while square>0:
        digit=square%10
        sum+=digit
        square//=10
    if sum==i:
        count+=1
        list+=[i]
print(list)
print(count)




       
       


