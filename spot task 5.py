print("///Question 1.1///")
for i in range(1,6):
    for j in range(1,i+1):
        print(i,end="")
    print()

print("///Question 1.2///")
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end="")
    print()

print("///Question 1///")
tuple =("apple","banana","grapes","kiwi","orange")
print(tuple)

print("///Question 2///")
tuple1 =(10,23,55,12,34)
print("first element :",tuple1[0])
print("last element :",tuple1[-1])
if len(tuple1)%2==0:
    print(tuple1[len(tuple1)//2])
    print(tuple1[len(tuple1)//2-1])
else:
    print(tuple1[len(tuple1)//2])

print("///Question 3///")
numbers=(1,2,3,4,5)
print("Total :",len(numbers))

print("///Question 4///")
num=(1,2,3,2,4,2,5)
print("count :",num.count(2))

print("///Question 5///")
n=(10,20,30,40,50)
print("position :",n.index(30))

print("///Question 6///")
t=(5,10,15,20)
if 15 in t:
    print("15 exists")
else:
    print("15 does not exists")

print("///Question 7///")
t1=(5,10,15,20)
print("maximum :",max(t1))
print("minimum :",min(t1))
print("sum :",sum(t1))

print("///Question 8///")
t3=(10,20,30,40,50)
for i in t3:
    print(i)
print("///Question 9///")
t4=(10,20,30,40,50)
for i in t4:
    print(t4[::-1])

print("///Question 10///")
t4=(1,2,3,4,5,6,7,8)
even=0
odd=0
for i in t4:
    if i%2==0:
        even += 1
    else:
        odd += 1
print("even :",even)
print("odd :",odd)