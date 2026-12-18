"""print("///Question 1///")
def sum_fun():
    num1 = 30
    num2 = 60
    num = num1+num2
    return num
print("sum of numbers :",sum_fun())

print("///Question 2///")
def cube():
    n=3
    n1=n**3
    return n1
print("cube :",cube())

print("///Question 3///")
def add(num1,num2):
    sum1 = num1+num2
    return sum1
num1 =int(input("Enter the number :"))
num2 =int(input("Enter the number :"))
print("sum :",add(num1,num2))

print("///Question 4///")
def largest(a,b,c):
    max_value =max(a,b,c)
    return max_value
a =int(input("enter the number :"))
b =int(input("Enter the number :"))
c =int(input("Enter the number :"))
print("largest :",largest(a,b,c))

def largest(a,b,c):
    if a>b:
        if a>c:
            return a
        else:
            return c
    else:
        if b>c:
            return b
        else:
            return c
a=int(input("Enter the numberc:"))
b=int(input("Enter the number :"))
c=int(input("Enter the number"))
print("largest :",largest(a,b,c))
print("///Question 1///")
def duplicate(a):
    d=[]
    for i in a:
        if a.count(i)>1 and i not in d:
            d.append(i)
            print("duplicate :",d)
def unique(a):
    u=[]
    for i in a:
        if a.count(i)==1 and i not in u:
            u.append(i)
            print("unique :",u)
def frequency(a):
    f=[]
    for i in a:
        if i not in f:
            print(i,"=",a.count(i))
            f.append(i)
            print("frequency :",f)
newlist = list(map(int, input("Enter the elements: ").split()))
duplicate(newlist)
unique(newlist)
frequency(newlist)

print("///Question 2///")
def secondlargest(a):
    largest = a[0]
    second = a[0]

    for i in a:
        if i > largest:
            second = largest
            largest = i
        elif i > second and i != largest:
            second = i

    print("Largest =", largest)
    print("Second Largest =", second)


newlist = list(map(int, input("Enter the elements: ").split()))
secondlargest(newlist)"""
