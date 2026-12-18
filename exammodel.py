"""print("///Exercise 1///")
name=(input("Enter the string :"))
count=0
for i in name:
    if i in "aeiouAeiou":
        count=count+1
print(count)

print("///Exercise 2///")
name=list(input("Enter the world :"))
newlist=[]
for i in name:
    name1=str(name)
    x=name1.startswith()
    newlist=list(x)
print(newlist)

print("///Exercise 3///")
n=int(input("Enter the number :"))
for i in range(2,n):
    if n%i==0:
        print("True")
    else:
        print("False")

print("///Exercise 4///")
def number(a):
    x=min(a)
    y=max(a)
    return x,y
a=list(input("enter the number"))
print(number(a))

print("///Exercise 5///")
def pallindrome(x):
    if x[::-1]==x:
        return True
    else:
        return False
x=(input("Enter the string :"))
print("Pallindrome :",(pallindrome(x)))

print("///Exercise 6///")
from statistics import mean
def number(list1):
    a=mean(list1)
    b=sum(list1)
    return "sum=",b, "mean=",a
list1=list(map(int,input("enter the numbers :").split()))
print("sum :",number(list1))

print("///Exercise 7///")
def pallin(a):
    x=a[::-1]
    return x
a=(input("Enter the string :"))
print(pallin(a))
"""
print("///Exercise 8///")
def commom(a,b):
    newlist=[]
    x=set
        

