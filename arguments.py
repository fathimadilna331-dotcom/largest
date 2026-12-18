"""print("///Q 1///")
def add(a,b):
    return a+b
a=int(input("enter the number :"))
b=int(input("enter the number :"))
print("sum :",add(a,b))


print("///Q 2///")
def area_rectangle(length,width):
    return length*width
length=int(input("Enter the number :"))
width=int(input("Enter the number :"))
print("Area of rectangle :",area_rectangle(length,width))


print("///Q 3///")
def student_info(name,age,city):
    print("name =",name,"age =",age,"city =",city)
student_info(name="dilna",age=21,city="aluva")

print("///Q 4///")
def simple_interest(p,t,r):
    return (p*t*r)/100
print("simple_interest",simple_interest(p=3,t=5,r=4))

print("///Q 5 ///")
def func_greet(name,message="Good morning"):
    print(message,"My name is",name)
func_greet(name="dilna")

print("///Q 6///")
def calculate_bill(amount,tax=18):
    total=(amount*tax)/100
    total1=amount+total
    return total
print(calculate_bill(amount=2000))

print("///Q 7///")
def num(*numbers):
    print("sum =",sum(numbers))
num(2,3,4,5,6)


print("///Q 8///")
def number(*numbers):
    print("maximum =",max(numbers))
number(3,4,6,7,10)


print("///Q 9///")
def display_profile(**details):
    print(details)
    display_profile(name="dilna",age=18)

print("///Q 10///")
def pallindrome(a):
    if a==a[::-1]:
        print("it is pallindrom")
    else:
        print("it is not pallindrom")
a=(input("Enter the name :"))
print(pallindrome(a))

print("///Q 11///")
def prime(a,b):
    list1=[]
    for i in range(a,b+1):
        if i>1:
            count=0
            for j in range(2,i):
                if i%j==0:
                    count=count+1
            if count==0:
                list1.append(i)
    return list1
a=int(input("Enter the first number:"))
b=int(input("Enter the ladt number :"))
print("number :",prime(a,b))
"""

print("///Q Anagram///")
def anagram(a,
          if a==b:
             print("it is anagram ")
          else:
             print("it is not anagram ")
a=(input("Enter the string "))
b=(input("Enter the string "))
print(anagram(a,b))

         