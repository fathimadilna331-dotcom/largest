"""print("///Question 1///")
numbers=[12,5,18,7,25,30,9,42]
newlist=[]
for x in numbers:
    x=x*x
    newlist.append(x)
print(newlist)
print("///Question 2///")
numbers=[12,5,18,7,25,30,9,42]
newlist1=[]
newlist2=[]
for x in numbers:
    if x%2==0:
        newlist1.append(x)
    else:
        newlist2.append(x)
print("even :",newlist1)
print("odd :",newlist2)
print("//Question 3")
numbers=[12,5,18,7,25,30,9,42]
newlist3=[]
for x in numbers:
    x=x+10
    newlist3.append(x)
print(newlist3)"""
print("///Question 4//")
names=["Alice","Bob","Charlie","David","Eva"]
newlist=[x.upper() for x in names]
print("upper case",newlist)
newlist=[x.lower() for x in names]
print("lower case",newlist)
