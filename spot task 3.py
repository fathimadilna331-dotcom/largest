"""numbers=[45,12,89,23,67]
number1=[32,54,21]
numbers.sort()
print("Sort :",numbers)
numbers.sort(reverse = True)
print("Accending :",numbers)
numbers.append(100)
print("Add :",numbers)
numbers.insert(3,50)
print("insert :",numbers)
numbers.remove(23)
print("Remove :",numbers)
print("last number :",numbers.pop())
print("index 89 :",numbers.index(89))
print("count 12 :",numbers.count(12))
numbers.sort(reverse = True)
print("Reverse :",numbers)
num=numbers.copy()
print("copy :",num)
numbers.extend(number1)
print("combine :", numbers)
numbers [1]=999
print("replace :",numbers)
length=len(numbers)
print("length :",length)
if 67 in numbers:
    print("Yes it is in the list")
numbers.clear()
print("clear :",numbers)"""
print("///QUESTION 3///")
n=str(input("enter the string"))
ch=(input("enter the charecter to search :"))
count=0
for i in n:
    if ch==i:
        count=count+1
print("occurence of given character :",count)
